# Request mocking

Use synthetic data in a task-owned browser. On 0.1.26, inspect
`route-list` before adding a mock. Choose an exact, previously unused
pattern and verify response content and hit counts. Use a distinct
browser session when other handlers could overlap.

```bash
playwright-cli -s=task-id route-list
playwright-cli -s=task-id route "http://127.0.0.1:8000/data.json" --resource-type=fetch --body-file=/absolute/private/task/mock.json
playwright-cli -s=task-id route "http://127.0.0.1:8000/blocked" --abort=timedout
# Exercise the application, then inspect hits and errors.
playwright-cli -s=task-id route-list
playwright-cli -s=task-id unroute "http://127.0.0.1:8000/data.json"
playwright-cli -s=task-id unroute "http://127.0.0.1:8000/blocked"
playwright-cli -s=task-id route-list
```

Choose at most one of `--body`, `--body-file`, `--abort` and `--upstream`.
An abort simulates transport failure. Use `--status=503` to exercise an
HTTP error response. A file supplies its content type by extension. Resource
filters distinguish fetch from XHR or document traffic. Avoid forwarding
requests to another origin or changing CORS unless explicitly requested
for an authorized fixture. Check the installed help for version support.

Remove only routes added by this task, even on failure. Never clear all
routes as routine cleanup. Verify the original response after removal.
Keep advanced examples below in disposable test contexts and unregister
each handler when done.

## URL Patterns

```text
**/api/users           - Exact path match
**/api/*/details       - Wildcard in path
**/*.{png,jpg,jpeg}    - Match file extensions
**/search?q=*          - Match query parameters
```

## Advanced Mocking with run-code

For conditional responses, request body inspection, response modification, or delays:

### Conditional Response Based on Request

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/login', route => {
    const body = route.request().postDataJSON();
    if (body.username === 'admin') {
      route.fulfill({ body: JSON.stringify({ token: 'mock-token' }) });
    } else {
      route.fulfill({ status: 401, body: JSON.stringify({ error: 'Invalid' }) });
    }
  });
}"
```

### Modify Real Response

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/user', async route => {
    const response = await route.fetch();
    const json = await response.json();
    json.isPremium = true;
    await route.fulfill({ response, json });
  });
}"
```

### Simulate Network Failures

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/offline', route => route.abort('internetdisconnected'));
}"
# Options: connectionrefused, timedout, connectionreset, internetdisconnected
```

### Delayed Response

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/slow', async route => {
    await new Promise(r => setTimeout(r, 3000));
    route.fulfill({ body: JSON.stringify({ data: 'loaded' }) });
  });
}"
```
