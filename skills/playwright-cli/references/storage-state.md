# Storage Management

Use isolated test sessions. Examples that inspect or clear storage are for
synthetic data only. Never dump a real profile to diagnose a login.

## Storage State

Use separate task-owned sessions and a private absolute file path.
In 0.1.26 the tested export restored cookies and localStorage. It did
not restore sessionStorage or IndexedDB. Validate authenticated behavior
after navigation. If required state is missing, use the authorized login
flow. Do not collect broader credentials to compensate.

```bash
# The source session already has authorized synthetic state.
playwright-cli -s=source-id state-save /absolute/private/task/auth.json
playwright-cli -s=target-id open
playwright-cli -s=target-id state-load /absolute/private/task/auth.json
playwright-cli -s=target-id goto http://127.0.0.1:8000
playwright-cli -s=target-id snapshot
playwright-cli -s=target-id close
```

Close the source session when its task finishes. Keep the destination
isolated. Opening another browser after loading state can lose that state.

### Storage State File Format

The saved file contains:

```json
{
  "cookies": [
    {
      "name": "session_id",
      "value": "abc123",
      "domain": "example.com",
      "path": "/",
      "expires": 1893456000,
      "httpOnly": true,
      "secure": true,
      "sameSite": "Lax"
    }
  ],
  "origins": [
    {
      "origin": "https://example.com",
      "localStorage": [
        { "name": "theme", "value": "dark" },
        { "name": "user_id", "value": "12345" }
      ]
    }
  ]
}
```

## Cookies

### List All Cookies

```bash
playwright-cli cookie-list
```

### Filter Cookies by Domain

```bash
playwright-cli cookie-list --domain=example.com
```

### Filter Cookies by Path

```bash
playwright-cli cookie-list --path=/api
```

### Get Specific Cookie

```bash
playwright-cli cookie-get session_id
```

### Set a Cookie

```bash
# Basic cookie
playwright-cli cookie-set session abc123

# Cookie with options
playwright-cli cookie-set session abc123 --domain=example.com --path=/ --httpOnly --secure --sameSite=Lax

# Cookie with expiration (Unix timestamp)
playwright-cli cookie-set remember_me token123 --expires=1893456000
```

### Delete a Cookie

```bash
playwright-cli cookie-delete session_id
```

### Clear All Cookies

```bash
playwright-cli cookie-clear
```

### Advanced: Multiple Cookies or Custom Options

For complex scenarios like adding multiple cookies at once, use `run-code`:

```bash
playwright-cli run-code "async page => {
  await page.context().addCookies([
    { name: 'session_id', value: 'sess_abc123', domain: 'example.com', path: '/', httpOnly: true },
    { name: 'preferences', value: JSON.stringify({ theme: 'dark' }), domain: 'example.com', path: '/' }
  ]);
}"
```

## Local Storage

### List All localStorage Items

```bash
playwright-cli localstorage-list
```

### Get Single Value

```bash
playwright-cli localstorage-get token
```

### Set Value

```bash
playwright-cli localstorage-set theme dark
```

### Set JSON Value

```bash
playwright-cli localstorage-set user_settings '{"theme":"dark","language":"en"}'
```

### Delete Single Item

```bash
playwright-cli localstorage-delete token
```

### Clear All localStorage

```bash
playwright-cli localstorage-clear
```

### Advanced: Multiple Operations

For complex scenarios like setting multiple values at once, use `run-code`:

```bash
playwright-cli run-code "async page => {
  await page.evaluate(() => {
    localStorage.setItem('token', 'jwt_abc123');
    localStorage.setItem('user_id', '12345');
    localStorage.setItem('expires_at', Date.now() + 3600000);
  });
}"
```

## Session Storage

### List All sessionStorage Items

```bash
playwright-cli sessionstorage-list
```

### Get Single sessionStorage Value

```bash
playwright-cli sessionstorage-get form_data
```

### Set sessionStorage Value

```bash
playwright-cli sessionstorage-set step 3
```

### Delete Single sessionStorage Item

```bash
playwright-cli sessionstorage-delete step
```

### Clear sessionStorage

```bash
playwright-cli sessionstorage-clear
```

## IndexedDB

### List Databases

```bash
playwright-cli run-code "async page => {
  return await page.evaluate(async () => {
    const databases = await indexedDB.databases();
    return databases;
  });
}"
```

### Delete Database

```bash
playwright-cli run-code "async page => {
  await page.evaluate(() => new Promise((resolve, reject) => {
    const request = indexedDB.deleteDatabase('myDatabase');
    request.onsuccess = () => resolve();
    request.onerror = () => reject(request.error);
    request.onblocked = () => reject(new Error('Database deletion blocked by an open connection'));
  }));
}"
```

## Security notes and ownership

State exports can contain authentication credentials. Store every export in a
private task directory outside the repository, using an explicit absolute path.
The example filenames above describe syntax; they are not safe repository output
locations. An ignore glob alone is not a confidentiality control.

Use synthetic credentials in fixtures. Do not print live cookies or tokens into
logs or commit/export them as evidence. Reuse user-owned state only within the
user's authorized task, and leave it intact afterward. Remove only state created
and owned by this task when it is no longer needed. Ephemeral browser sessions
avoid persistent profiles, but explicit `state-save` still writes a sensitive file.
