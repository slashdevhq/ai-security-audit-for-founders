// Opens audit.html in headless Chrome and uses it like a person would. No installs.
//
//   node tests/page_check.mjs                 check the page
//   node tests/page_check.mjs some/folder     also save screenshots and a PDF there
//
// Needs Node 22 or newer. Set CHROME to your browser's path if it isn't found.
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const page = pathToFileURL(process.env.PAGE || join(root, "audit.html")).href;
const data = JSON.parse(readFileSync(join(root, "data/questions.json"), "utf8"));
const save = process.argv[2];
const chrome = [process.env.CHROME, "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"]
  .find((path) => path && existsSync(path));
if (!chrome) { console.error("Chrome not found. Set CHROME to its path."); process.exit(2); }

let checks = 0, failed = 0;
function check(name, ok, detail = "") {
  checks += 1;
  if (!ok) { failed += 1; console.log(`FAILED  ${name} ${detail}`); }
}
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

const profile = mkdtempSync(join(tmpdir(), "page-check-"));
const browser = spawn(chrome, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "--no-first-run", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
const address = await new Promise((resolve, reject) => {
  let text = "";
  browser.stderr.on("data", (part) => { text += part; const m = text.match(/ws:\/\/\S+/); if (m) resolve(m[0]); });
  setTimeout(() => reject(new Error("Chrome did not start")), 30000).unref();
});

const socket = new WebSocket(address);
await new Promise((resolve) => socket.addEventListener("open", resolve));
let last = 0, session;
const waiting = new Map(), requests = [], problems = [];
socket.addEventListener("message", ({ data: text }) => {
  const message = JSON.parse(text);
  if (message.id) { waiting.get(message.id)(message); waiting.delete(message.id); }
  if (message.method === "Network.requestWillBeSent") requests.push(message.params.request.url);
  if (message.method === "Runtime.exceptionThrown") problems.push(message.params.exceptionDetails.text);
  if (message.method === "Log.entryAdded") problems.push(message.params.entry.text);
});
const send = (method, params = {}) => new Promise((resolve, reject) => {
  last += 1;
  waiting.set(last, (m) => (m.error ? reject(new Error(`${method}: ${m.error.message}`)) : resolve(m.result)));
  socket.send(JSON.stringify({ id: last, method, params, sessionId: session }));
});
const run = async (code) => {
  const { result, exceptionDetails } = await send("Runtime.evaluate", { expression: `(() => { ${code} })()`, returnByValue: true });
  if (exceptionDetails) throw new Error(exceptionDetails.exception?.description || exceptionDetails.text);
  return result.value;
};
const open = async (width) => {
  await send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: false });
  await send("Page.navigate", { url: page });
  for (let i = 0; i < 100 && !(await run("return document.readyState === 'complete' && location.protocol === 'file:'")); i += 1) await new Promise((r) => setTimeout(r, 50));
};
const pick = (types) => run(`for (const type of ${JSON.stringify(types)}) document.querySelector('#types input[value="' + type + '"]').click();`);
const answer = (id, value) => run(`document.querySelector('input[name="${id}"][value="${value}"]').click();`);
const shot = async (name, full = true) => {
  if (!save) return;
  const { data: image } = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: full });
  writeFileSync(join(save, name), Buffer.from(image, "base64"));
};
// The list as groups: heading, then the lines under it.
const list = () => run(`const groups = {}; let now;
  for (const node of document.querySelectorAll("#list h3, #list h4, #list .plain > li")) {
    if (node.tagName === "H3") groups[now = node.textContent.replace(/ \\(\\d+\\)$/, "")] = []; else groups[now].push(node.textContent);
  } return groups;`);
const overflow = () => run("return document.documentElement.scrollWidth - document.documentElement.clientWidth");

try {
  const { targetId } = await send("Target.createTarget", { url: "about:blank" });
  session = (await send("Target.attachToTarget", { targetId, flatten: true })).sessionId;
  for (const part of ["Page", "Runtime", "Network", "Log"]) await send(`${part}.enable`);
  const ranked = (questions) => [...questions].sort((a, b) => a.rank - b.rank);

  for (const width of [375, 1440]) {
    await open(width);
    check(`${width}: starts with no questions`, (await run("return document.querySelectorAll('.question').length")) === 0);
    check(`${width}: empty page fits`, (await overflow()) <= 0);
    await shot(`start-${width}.png`);

    for (const type of Object.keys(data.types)) {
      await open(width);
      await pick([type]);
      const mine = data.questions.filter((q) => q.applies.includes(type));
      const asked = await run("return [...document.querySelectorAll('.question input[value=yes]')].map((i) => i.name)");
      check(`${width} ${type}: asks the right questions, in the asking order`, same(asked, [...mine].sort((a, b) => a.ask - b.ask).map((q) => q.id)));
      let groups = await list();
      check(`${width} ${type}: unanswered is never a pass`, groups["Not answered yet"]?.length === mine.length && !groups["You said yes"]);

      // Answers go round: no, not sure, doesn't apply, yes, skipped.
      const given = {};
      for (const [i, q] of mine.entries()) {
        given[q.id] = ["no", "unsure", "na", "yes", null][i % 5];
        if (given[q.id]) await answer(q.id, given[q.id]);
      }
      groups = await list();
      const open_ = ranked(mine.filter((q) => ["no", "unsure"].includes(given[q.id])));
      for (const [key, priority] of Object.entries(data.priorities)) {
        check(`${width} ${type}: ${priority.name} in order`, same(groups[priority.name] || [], open_.filter((q) => q.priority === key).map((q) => q.action)));
      }
      for (const [value, title] of [["na", "You said it doesn't apply"], ["yes", "You said yes"], [null, "Not answered yet"]]) {
        const expected = ranked(mine.filter((q) => given[q.id] === value)), got = groups[title] || [];
        check(`${width} ${type}: "${title}" is complete`, got.length === expected.length && got.every((text, i) => text.startsWith(expected[i].question)));
      }
      check(`${width} ${type}: questions not asked are listed`, (groups["Not asked, because of what you picked"] || []).length === data.questions.length - mine.length);
      const said = await run("return document.getElementById('list').innerText");
      const shown = await run("return Object.fromEntries([...document.querySelectorAll('#list .item')].map((i) => [i.querySelector('h4').textContent, i.textContent]))");
      check(`${width} ${type}: shows every "take care"`, open_.every((q) => !q.careful || shown[q.action].includes("Take care: " + q.careful)));
      check(`${width} ${type}: shows every note for this type`, open_.every((q) => !q.byType?.[type] || shown[q.action].includes(q.byType[type])));
      check(`${width} ${type}: every fix and proof is there`, open_.every((q) => [...q.fix, q.proof].every((text) => shown[q.action].includes(text))));
      check(`${width} ${type}: says unanswered is open`, said.includes("Treat these as open. No answer is not a yes."));
      check(`${width} ${type}: says nobody checked a yes`, said.includes("Nobody has checked these."));
      check(`${width} ${type}: says how to check first`, open_.every((q) => said.includes(q.check[0]) === Boolean(q.checkFirst || given[q.id] === "unsure")));
      check(`${width} ${type}: gives no score`, !/score|\d+ ?%|you're secure[^.]*!|all clear|passed/i.test(said));
      check(`${width} ${type}: says it proves nothing`, said.includes("doesn't prove that you're secure"));
      check(`${width} ${type}: fits`, (await overflow()) <= 0, `${await overflow()} px too wide`);
      await run("for (const d of document.querySelectorAll('details')) d.open = true;");
      check(`${width} ${type}: fits with all help open`, (await overflow()) <= 0);
      if (type === "store") {
        await run("for (const d of document.querySelectorAll('details')) d.open = false;");
        await shot(`store-${width}.png`);
        await run("document.querySelector('#list').scrollIntoView();");
        await shot(`store-list-${width}.png`, false);
      }
    }

    // Everything on the list at once, with a very long word in each line.
    await open(width);
    await pick(Object.keys(data.types));
    for (const value of ["no", "unsure"]) {
      await run(`for (const i of document.querySelectorAll('input[value=${value}]')) i.click();`);
      check(`${width}: a full "${value}" list fits`, (await overflow()) <= 0, `${await overflow()} px too wide`);
      const shown = await run("return Object.fromEntries([...document.querySelectorAll('#list .item')].map((i) => [i.querySelector('h4').textContent, i.textContent]))");
      check(`${width}: a full "${value}" list has every warning and note`, data.questions.every((q) => [q.careful && "Take care: " + q.careful, ...Object.values(q.byType || {})].filter(Boolean).every((text) => shown[q.action].includes(text))));
    }
    await run("for (const n of document.querySelectorAll('#list h4, #list p, #list li, .question legend, summary')) n.append(' ' + 'w'.repeat(120));");
    check(`${width}: very long words fit`, (await overflow()) <= 0, `${await overflow()} px too wide`);

    // The emergency steps are on the page.
    await open(width);
    const urgent = await run("const d = document.querySelector('.urgent'); d.open = true; return d.innerText");
    check(`${width}: has the first hour`, data.firstHour.every((step) => urgent.includes(step.title) && urgent.includes(step.text)));
    check(`${width}: first hour fits`, (await overflow()) <= 0);
    await shot(`urgent-${width}.png`, false);

    // Changing what you run keeps your answers.
    await open(width);
    await pick(["store"]);
    await answer("dmarc", "no");
    await pick(["custom"]);
    check(`${width}: answers stay when you add a type`, await run("return document.querySelector('input[name=dmarc][value=no]').checked"));
    check(`${width}: two types ask for both`, (await run("return document.querySelectorAll('.question').length")) === data.questions.filter((q) => q.applies.includes("store") || q.applies.includes("custom")).length);

    // Yes to everything is still not a pass.
    await run("for (const i of document.querySelectorAll('input[value=yes]')) i.click();");
    check(`${width}: all yes is not a pass`, (await run("return document.getElementById('list').innerText")).includes("That isn't proof that you're secure"));
    const small = await run(`return [...document.querySelectorAll(".answers label, .types label, button, summary")].filter((n) => n.getBoundingClientRect().height < 44).length`);
    check(`${width}: buttons are big enough to tap`, small === 0, `${small} too small`);
  }

  // Keyboard: Tab reaches the first box, Space picks it, and an arrow key chooses an answer.
  await open(1440);
  const key = async (name, code, text) => {
    await send("Input.dispatchKeyEvent", { type: text ? "keyDown" : "rawKeyDown", key: name, code: name === " " ? "Space" : name, windowsVirtualKeyCode: code, text });
    await send("Input.dispatchKeyEvent", { type: "keyUp", key: name, code: name === " " ? "Space" : name, windowsVirtualKeyCode: code });
  };
  for (let i = 0; i < 3; i += 1) await key("Tab", 9); // the emergency steps, the list link, then the first choice
  check("keyboard: Tab reaches the first choice", (await run("return document.activeElement.value")) === "store");
  await key(" ", 32, " ");
  check("keyboard: Space picks it", (await run("return document.querySelectorAll('.question').length")) > 0);
  await run("document.querySelector('.question input').focus();");
  await key("ArrowRight", 39);
  check("keyboard: arrow keys answer", (await run("return document.querySelector('.question input:checked')?.value")) === "no");
  check("keyboard: focus can be seen", (await run("return getComputedStyle(document.activeElement).outlineStyle")) !== "none");
  const names = (await send("Accessibility.getFullAXTree")).nodes.filter((n) => ["radio", "checkbox", "button", "link"].includes(n.role?.value) && !n.ignored);
  check("screen reader: every control has a name", names.length > 50 && names.every((n) => n.name?.value));

  // Nothing is kept after a reload.
  await open(1440);
  check("reload forgets the answers", (await run("return document.querySelectorAll('input:checked').length")) === 0);
  check("nothing is stored", (await run("return localStorage.length + sessionStorage.length + document.cookie.length")) === 0);

  // Print shows the list only.
  await pick(["store"]);
  for (const q of data.questions.filter((q) => q.applies.includes("store"))) await answer(q.id, ["no", "unsure", "na", "yes"][q.rank % 4]);
  await send("Emulation.setEmulatedMedia", { media: "print" });
  const visible = (what) => run(`return getComputedStyle(document.querySelector("${what}")).display !== "none"`);
  check("print: hides the questions", !(await visible(".ask")) && !(await visible(".bar")) && !(await visible("#list button")));
  check("print: shows the list", await visible("#list"));
  await send("Emulation.setEmulatedMedia", { media: "" });
  const { data: pdf } = await send("Page.printToPDF", { preferCSSPageSize: true });
  check("print: makes a PDF", Buffer.from(pdf, "base64").length > 10000);
  if (save) writeFileSync(join(save, "print.pdf"), Buffer.from(pdf, "base64"));

  const outside = requests.filter((url) => url !== page);
  check("no network requests", outside.length === 0 && requests.length > 0, outside.join(" "));
  check("no errors in the console", problems.length === 0, problems.join(" | "));
} finally {
  browser.kill();
  await new Promise((resolve) => browser.on("exit", resolve));
  rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
}
console.log(failed ? `${failed} of ${checks} page checks failed.` : `All ${checks} page checks passed.`);
process.exit(failed ? 1 : 0);
