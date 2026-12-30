# Local SDKs

Python: `from sdk.client import run`. Node/TypeScript: `import {run} from './sdk/client.mjs'`. Pass an absolute executable path, a domain JSON object, and optionally the command `advanced`. The SDK launches the native Blood binary without a shell and uses a temporary input file removed afterwards. Results are JSON objects. It does not upload data or use a network service.
