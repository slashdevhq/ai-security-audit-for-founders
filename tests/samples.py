"""Two sets of made-up files with fake secrets in them, and the answers.

Every fake key is joined from parts while the tests run, so no key-shaped text is saved in this repo.
P(...) is a line with a planted secret. S(...) is a safe line that could fool a scanner.
Set one was used while writing scan.py. Set two was written afterwards, in other styles, and scan.py was
not changed to score better on it.
"""
import base64
import json
from collections import namedtuple

P = namedtuple("P", "what line")
S = namedtuple("S", "what line")

BODY = "a1B2c3D4e5F6g7H8i9J0k1L2m3N4"
HEX = "0a1b2c3d4e5f60718293a4b5c6d7e8f9"


def token(role):
    def part(data):
        return base64.urlsafe_b64encode(json.dumps(data).encode()).decode().rstrip("=")
    return ".".join([part({"alg": "HS256", "typ": "JWT"}), part({"role": role, "iss": "demo"}), BODY])


KEYS = {
    "Stripe secret key": "sk_" + "live_" + BODY,
    "Stripe webhook secret": "wh" + "sec_" + BODY,
    "Shopify token": "shp" + "at_" + HEX,
    "Supabase secret key": "sb_" + "secret_" + BODY,
    "Anthropic API key": "sk-" + "ant-api03-" + BODY,
    "OpenAI-style API key": "sk-" + "proj-" + BODY,
    "AWS access key": "AK" + "IA" + "ABCDEFGH12345678",
    "GitHub token": "gh" + "p_" + BODY + "abcdefgh",
    "GitLab token": "gl" + "pat-" + BODY,
    "npm token": "np" + "m_" + BODY + "abcdefgh",
    "Slack token": "xo" + "xb-" + BODY,
    "Slack webhook address": "https://hooks." + "slack.com/services/T0" + "DEMO123/B0" + "DEMO456/" + BODY,
    "SendGrid key": "S" + "G." + BODY + "." + BODY + "abcdefgh",
    "Mailchimp key": HEX + "-us" + "21",
    "HubSpot token": "pat" + "-na1-" + "0a1b2c3d-4e5f-6071-8293-a4b5c6d7e8f9",
    "Airtable token": "pat" + BODY[:14] + "." + HEX + HEX,
    "Google API key": "AI" + "za" + BODY + "abcdefg",
    "Google client secret": "GOC" + "SPX-" + BODY,
    "Private key": "-----BEGIN " + "OPENSSH PRIVATE " + "KEY-----",
    "Web address with a password in it": "postgres" + "://admin:" + BODY + "@db.demo.test/app",
}
K = KEYS

SET_ONE = {
    "notes/logins.txt": [
        "Website things",
        P("Password in a note", "password: " + "Maple" + "Tree42!"),
        P("Password after a dash", "Hosting password - " + "river" + "Stone88"),
        P("Password in a sentence", "the wifi password is " + "Coffee" + "2024!"),
        S("Advice about passwords", "Password: must be changed by each new person"),
        S("A sentence about passwords", "We should all use a password manager."),
    ],
    "settings/.env": [
        P("Stripe key in a settings file", "PAYMENTS=" + K["Stripe secret key"]),
        P("Database password", "DB_PASSWORD=" + "kite" + "Harbor77"),
        P("Database address", "DATABASE_URL=" + K["Web address with a password in it"]),
        P("Shopify token", "STORE=" + K["Shopify token"]),
        S("Empty password", "ADMIN_PASSWORD="),
        S("Public Stripe key", "STRIPE_PUBLIC_API_KEY=pk_" + "live_" + BODY),
        S("A number", "MAX_TOKEN=4000"),
    ],
    "app/config.js": [
        P("AI key in code", "const ai = '" + K["Anthropic API key"] + "';"),
        P("Password in code", "const admin = { password: '" + "lemon" + "Cart55' };"),
        P("Login header", "headers: { Authorization: 'Bearer " + BODY + "' }"),
        S("Key read from a setting", "const apiKey = process.env.API_KEY2;"),
        S("Password from a form", "const password = getValue(form, 1);"),
        S("Type of a field", "type User = { password: string; token: string }"),
    ],
    "app/settings.json": [
        "{",
        P("Password in JSON", '  "smtp_password": "' + "plum" + 'Window31",'),
        P("Database rules key", '  "db": "' + token("service_role") + '",'),
        S("Public database key", '  "public": "' + token("anon") + '",'),
        S("Not filled in", '  "api_key": ""'),
        "}",
    ],
    "docs/setup.md": [
        P("GitHub token in a guide", "Run it with `" + K["GitHub token"] + "`"),
        P("Password in a table", "| Password | " + "Garden" + "Gate19 |"),
        S("A link about passwords", "Password help: https://example.com/reset1"),
        S("Where to find a key", "API key: ask the person who runs the store"),
    ],
    "exports/people.csv": [
        P("Password manager export", "name,url,username,password"),
        "Demo bank,https://bank.example.com,demo," + "tulip" + "Bridge64",
    ],
    "exports/products.csv": [
        S("Product list", "name,price,sku"),
        "Demo mug,12.00,MUG-0001",
    ],
    "keys/server.pem": [P("Private key", K["Private key"]), BODY],
    "handover from designer.txt": [
        "Hi! Here is everything for the site.",
        P("Login and password with a slash", "cpanel login: demo / " + "Orchid" + "Lamp27"),
        "Password:",
        P("Password on the next line", "Orchid" + "Lamp28"),
        P("Short form", "pw: " + "Orchid" + "Lamp29"),
        P("Password with a note in brackets", "Password (new): " + "Orchid" + "Lamp30"),
        P("Letters only", "password: " + "orchidlampshade"),
        P("Phrase with spaces", "password: " + "orchid lamp shade river"),
        S("A reminder", "Password was changed in March 2026"),
    ],
    "team chat export.txt": [
        P("Password sent in chat", "[10:42] Sam: try " + "Walnut" + "Desk90 for the store login"),
        P("Key sent in chat", "[10:44] Ana: new one is " + K["OpenAI-style API key"]),
        P("PIN", "[10:51] Sam: alarm pin is 48" + "2913"),
        S("Order number", "[11:02] Ana: order A1B2C3D4E5 has shipped"),
        S("A question", "[11:05] Sam: what is the password? I forgot"),
    ],
    "anmeldung.txt": [
        P("German", "Passwort: " + "Birke" + "Fenster12"),
        P("Spanish", "contraseña: " + "Roble" + "Ventana12"),
    ],
    "wp-config.php": [
        P("WordPress database password", "define( 'DB_PASSWORD', '" + "cedar" + "Roof81' );"),
        P("WordPress secret", "define( 'AUTH_KEY', '" + "v8}pQ" + "2~kLm9!rT4' );"),
        S("Database name", "define( 'DB_NAME', 'demo_shop1' );"),
    ],
    "deploy.sh": [
        P("Password in a command", "mysql -u admin -p" + "cedar" + "Roof82 shop"),
        P("Login in a command", "curl -u admin:" + "cedar" + "Roof83 https://api.example.test/orders"),
        P("Password option", "backup --password " + "cedar" + "Roof84"),
        S("Password from a setting", 'mysql -u admin -p"$DB_PASS1" shop'),
    ],
    "config.yml": [
        P("YAML password", "  password: " + "cedar" + "Roof85"),
        "  api_key: >",
        P("YAML on the next line", "    " + BODY),
        P("AWS secret beside its ID", "  aws_secret_access_key: " + BODY + "/Abc+Def12345"),
        S("A file name", "  token_file: /run/secrets/token1"),
        S("A version", "  key_version: v2.10.4"),
    ],
    "main.py": [
        P("Key joined from two parts", 'KEY = "sk_" + "live_' + BODY + '"'),
        P("Slack webhook", 'HOOK = "' + K["Slack webhook address"] + '"'),
        P("Password as an argument", 'connect("demo", "' + "cedar" + 'Roof86")'),
        S("Password asked for", 'password = getpass("Password1: ")'),
        S("A hash for checking a file", 'sha256 = "' + HEX + HEX + '"'),
    ],
    "page.html": [
        P("Shopify token in a page", "<script>var t='" + K["Shopify token"] + "'</script>"),
        P("Key in a web address", '<img src="https://api.example.test/map?key=' + BODY + '">'),
        S("Password field", '<input type="password" name="password1" placeholder="Password">'),
    ],
    "server.conf": [
        P("XML password", "<password>" + "cedar" + "Roof87</password>"),
        P("Encoded login", "Authorization: Basic " + base64.b64encode(b"demo:cedar" + b"Roof88").decode()),
        S("A setting about passwords", "password_min_length = 12"),
    ],
    "accounts.csv": [
        P("Table with another heading", "site;login;pw"),
        "Demo shop;demo;" + "cedar" + "Roof89",
    ],
}


SET_TWO = {
    "Welcome pack.txt": [
        P("Door code", "Office door code is 77" + "41#"),
        P("Password after an arrow", "Booking system -> demo -> " + "Velvet" + "Pine61"),
        P("Password with a full stop", "Password. " + "Velvet" + "Pine62"),
        P("Password for a named service", "Password for the newsletter: " + "Velvet" + "Pine63"),
        P("Username and password on one line", "user demo pass " + "Velvet" + "Pine64"),
        P("French", "Mot de passe : " + "Velvet" + "Pine65"),
        P("Italian", "parola d'ordine: " + "Velvet" + "Pine66"),
        S("Where it is kept", "Password: see the password manager"),
        S("Phone number", "Support: 555-0142, ask for A11 desk"),
    ],
    "mail from supplier.eml": [
        P("Password with a capital label", "PASSWORD = " + "Velvet" + "Pine67"),
        P("Temporary password", "Your temporary password is: " + "Velvet" + "Pine68"),
        P("Split by a line ending", "Your key is " + "Velvet="),
        "Pine69abcd",
        S("A reset link with no key", "Reset it here: https://example.com/account/reset"),
        S("A ticket number", "Ticket: REQ-2026-00417b"),
    ],
    "settings.ini": [
        P("Password in quotes", "pass = '" + "amber" + "Field21'"),
        P("Mail login", "smtp_pass=" + "amber" + "Field22"),
        P("Unknown service", "mailer_credential=" + BODY),
        P("License key", "license=" + "AB12C-DE34F-GH56I-JK78L"),
        S("A path", "key_path=/etc/demo/keys/one.pub"),
        S("A colour", "token_color=#12ab9f"),
    ],
    "checkout.ts": [
        P("Stripe webhook secret", "verify(body, '" + K["Stripe webhook secret"] + "')"),
        P("Key with a fallback", "const key = process.env.PAY_KEY || '" + K["Stripe secret key"] + "'"),
        P("Password in an object", "auth: { user: 'demo', pass: '" + "amber" + "Field23' }"),
        P("Key with an unknown name", "const mapbox = '" + BODY + "'"),
        P("Key in an address", "fetch(`https://api.example.test/v1?api_key=" + BODY + "`)"),
        S("Key from a prompt", "const token = await getToken(user1)"),
        S("A test for a password rule", "expect(isStrong(password)).toBe(true)"),
        S("A package hash", '"integrity": "sha512-' + BODY + '=="'),
    ],
    "app.rb": [
        P("Arrow in Ruby", ":password => '" + "amber" + "Field24'"),
        P("Cache address", "Redis.new(url: 'redis" + "://:" + BODY + "@cache.demo.test:6379')"),
        S("Read from settings", "password = ENV.fetch('SHOP_PASSWORD1')"),
    ],
    "terraform.tfvars": [
        P("Password with wide spacing", 'db_password          = "' + "amber" + 'Field25"'),
        P("Key ID", 'access_key = "' + K["AWS access key"] + '"'),
        S("A size", 'token_lifetime = "15m30s"'),
    ],
    "old/backup of env": [
        P("Export line", "export SENDGRID=" + K["SendGrid key"]),
        P("Old line turned off", "# API_SECRET=" + BODY),
        P("Google client secret", "OAUTH=" + K["Google client secret"]),
        S("A region", "AWS_REGION=eu-west-1"),
    ],
    "logins.tsv": [
        P("Table split by tabs", "site\tuser\tPassword"),
        "demo\tdemo\t" + "amber" + "Field26",
    ],
    "chrome.json": [
        P("Saved passwords with another name", '{"origin": "https://example.com", "password_value": "' + "amber" + 'Field27"}'),
        S("A setting", '{"password_manager_enabled": true}'),
    ],
}


def write(folder, sample):
    """Create the made-up files and return {(file, line): (kind, what)}."""
    answers = {}
    for name, lines in sample.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(x if isinstance(x, str) else x.line for x in lines) + "\n", encoding="utf-8")
        for number, item in enumerate(lines, 1):
            if not isinstance(item, str):
                answers[(name, number)] = (type(item).__name__, item.what)
    return answers
