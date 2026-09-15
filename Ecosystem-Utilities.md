# Frust Utility Ecosystem

The core mathematics of Frust are supported by high-performance utility libraries, designed for real-time safety, strict memory layouts, and data-oriented design.

## 1. `frust_collections`
Specialized collections and concurrency primitives.
* **`RingBuffer`**: Fixed-size circular buffer arrays, completely audio-thread safe for DSP history and delays.
* **`SpscQueue`**: Single-producer, single-consumer lock-free queue for lockless UI-to-audio thread message passing.
* **`HashMap`**: General-purpose hash mapping implementation.

## 2. `frust_wave`
Media and audio parsing capabilities.
* **RIFF Parsing**: Utilities to decode native WAV files into normalized buffers.
* **PCM Conversions**: Bit-depth decoders (`pcm_16_to_f32`, `pcm_24_to_f32`).

## 3. `frust_ecs`
Data-oriented Entity Component System (ECS).
* **Entities**: Ultra-lightweight `EntityId` handles.
* **Registries**: Contiguous chunk memory layouts for perfect cache-locality.
* **Systems**: High-speed system iteration over queried components, essential for games and the MUD architecture.

## 4. `frust_json`
Data serialization and configuration loading.
* **AST Parsing**: Enum-based parsing (`JsonType` parsing variants) directly to the Frust AST.
* **Emitting**: Structured data export, crucial for persisting MUD state or interacting with the IDE Agent.

---
*To use any of these in your project, add them to your `frate.json` dependencies and use `frate update`.*
