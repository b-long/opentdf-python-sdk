# Connect RPC in OpenTDF Python SDK

This document describes the Connect RPC implementation in the OpenTDF Python SDK, which provides a modern HTTP-friendly alternative to traditional gRPC.

## Overview

Connect RPC is a protocol that brings the benefits of RPC to HTTP APIs. It's designed to be:
- **HTTP-compatible**: Works with standard HTTP infrastructure
- **Type-safe**: Generated from Protocol Buffer definitions
- **Efficient**: Binary protocol with JSON fallback
- **Simple**: Easy to debug and integrate

## Architecture

The SDK is split into two workspace packages:

- **Main SDK**: `packages/otdf-python/src/otdf_python/` - Core SDK functionality
- **Protocol Generation**: `packages/otdf-python-proto/` - Generated Connect RPC and protobuf files

### Generated Files

Connect RPC generates the following files in `packages/otdf-python-proto/src/otdf_python_proto/`:

- `*_connect.py` - Connect RPC client implementations (recommended)
- `*_pb2.py` - Protocol buffer message definitions
- `legacy_grpc/*_pb2_grpc.py` - Traditional gRPC clients (backward compatibility)

## Usage

### Client Creation

Connect RPC clients are created using the generated `*_connect.py` modules:

```python
from otdf_python_proto.kas.kas_connect import AccessServiceClientSync

kas_client = AccessServiceClientSync("https://example.com")
```

Each service also has an async client, without the `Sync` suffix (e.g. `AccessServiceClient`).

### Authentication

Pass authentication headers with each call:

```python
from otdf_python_proto.kas import kas_pb2

# Assuming `token` holds your auth token
response = kas_client.public_key(
    kas_pb2.PublicKeyRequest(algorithm="rsa:2048"),
    headers={"Authorization": f"Bearer {token}"},
)
```

## Regenerating Connect RPC Files

To regenerate the Connect RPC and protobuf files, from the repository root:

```bash
uv sync --all-packages
cd packages/otdf-python-proto
uv run python scripts/generate_connect_proto.py
```

### Download Fresh Proto Files

To download the protocol definitions before generating, from the repository root:

```bash
uv sync --all-packages
cd packages/otdf-python-proto
uv run python scripts/generate_connect_proto.py --download
```

### Requirements

- `buf` tool: `brew install bufbuild/buf/buf` (or see [official installation guide](https://buf.build/docs/installation))
- Python dependencies managed by `uv`

## Benefits Over gRPC

1. **HTTP Compatibility**: Works with load balancers, proxies, and other HTTP infrastructure
2. **Debugging**: Easy to inspect with standard HTTP tools
3. **Flexibility**: Supports both binary and JSON encoding
4. **Simplicity**: No special HTTP/2 requirements

## Migration from gRPC

If migrating from legacy gRPC clients:

1. Replace `*_pb2_grpc.py` imports with `*_connect.py`
2. Update client instantiation to use base URLs instead of channels
3. Pass authentication headers with each call instead of gRPC metadata

## Testing

Clients send requests with [pyqwest](https://pypi.org/project/pyqwest/), so tools that mock `httpx` (such as `respx`) do not intercept them. Instead, serve a fake service in-process:

```python
import pyqwest
from otdf_python_proto.kas import kas_pb2
from otdf_python_proto.kas.kas_connect import (
    AccessServiceClientSync,
    AccessServiceSync,
    AccessServiceWSGIApplication,
)
from pyqwest.testing import WSGITransport


class FakeAccessService(AccessServiceSync):
    def public_key(self, request, ctx):
        return kas_pb2.PublicKeyResponse(public_key="some-key", kid="r1")


def test_public_key():
    transport = WSGITransport(AccessServiceWSGIApplication(FakeAccessService()))
    client = AccessServiceClientSync(
        "http://localhost", http_client=pyqwest.SyncClient(transport=transport)
    )

    response = client.public_key(kas_pb2.PublicKeyRequest(algorithm="rsa:2048"))

    assert response.kid == "r1"
```

## Error Handling

Connect RPC provides structured error handling through standard HTTP status codes and error details:

```python
from connectrpc.errors import ConnectError

try:
    # Assuming `kas_client` and `request` are defined as in previous examples
    response = kas_client.rewrap(request)
except ConnectError as e:
    print(f"Connect RPC error: {e.code} - {e.message}")
    # Handle specific error types
```

## Performance Considerations

- Share one `pyqwest.SyncClient` between clients (via `http_client`) to reuse connections
- Configure appropriate timeouts for your use case (`timeout_ms`)
- Consider using binary encoding for high-throughput scenarios

## Additional Resources

For more information, see:
- [Connect RPC Documentation](https://connectrpc.com/docs/)
- [Connect Python Repository](https://github.com/connectrpc/connect-python)
- [OpenTDF Platform](https://github.com/opentdf/platform)
