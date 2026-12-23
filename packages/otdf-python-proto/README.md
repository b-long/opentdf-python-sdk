# OpenTDF Python Proto Generator

This workspace package generates Python protobuf files and Connect RPC clients from the OpenTDF platform proto definitions.

See [CONNECT_RPC.md](../../docs/CONNECT_RPC.md) for how to use the generated clients.

## Structure

- `proto-files/`: Raw `.proto` files downloaded from the OpenTDF platform
- `src/otdf_python_proto/`: Generated Python protobuf and Connect RPC client files
- `scripts/`: Generation scripts
- `buf.yaml`: Buf configuration for proto validation and management
- `buf.gen.yaml`: Buf generation configuration for Connect RPC and protobuf

Runtime dependencies are declared in `pyproject.toml`.

## Prerequisites

- [buf](https://buf.build/docs/installation)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Generating files

From the repository root:

```bash
uv sync --all-packages
cd packages/otdf-python-proto
uv run python scripts/generate_connect_proto.py
```

Add `--download` to fetch the proto files from the OpenTDF platform first, and `--tag` to choose which platform release to fetch.

This generates:
- `src/otdf_python_proto/**/*_connect.py` - Connect RPC clients (preferred)
- `src/otdf_python_proto/**/*_pb2.py` - Standard protobuf classes
- `src/otdf_python_proto/**/*_pb2.pyi` - Type stubs for better IDE support
- `src/otdf_python_proto/legacy_grpc/**/*_pb2_grpc.py` - Legacy gRPC clients (backward compatibility)

## Troubleshooting

- **`buf` not found**: install it using the link above.
- **`protoc-gen-connect-python` not found**: run `uv sync --all-packages`. A plain `uv sync` inside this package removes the plugin, which is a development dependency of `otdf-python`.
