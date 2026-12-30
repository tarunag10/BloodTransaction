# Local SDKs

Python: `from sdk.client import run`. Node/TypeScript: `import {run} from './sdk/client.mjs'`. Pass an absolute executable path, a domain JSON object, and optionally the command `advanced`. The SDK launches the native Blood binary without a shell and uses a temporary input file removed afterwards. Results are JSON objects. It does not upload data or use a network service.

The Node adapter rejects unsafe or non-integer JavaScript numbers (including unsafe output). Use Python for the full signed/unsigned 64-bit integer domain.

Version 0.3 adds the `pro` command; see `examples/pro.json`.
