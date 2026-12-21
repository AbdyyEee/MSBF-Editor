# Configurations

<!-- TOC -->

* [Configurations](#configurations)
    * [Loading a Configuration](#loading-a-configuration)
    * [Contributing](#contributing-)
    * [Getting Started](#getting-started)
    * [Node Definition](#node-definition)
        * [Parameters & Overrides](#parameters--overrides)
    * [`next_node_dependency`](#next_node_dependency)
    * [`id_overrides`](#id_overrides)
    * [Branch Specific Options](#branch-specific-options)
        * [`enum_options`](#enum_options)
        * [`case_format`](#case_format)

<!-- TOC -->

MSBF Editor supports loading and editing configurations, alongside extensible node definitions that format node data in
a readable manner.

## Loading a Configuration

1. Open the config tab
2. Switch to **Preset** to download an official game config, or **Local** to use your own one.
3. Select a configuration from the list click **Set**.
4. Choose your `Project` and `Node Config` then click apply.

![Loading](../screenshots/docs/loading.png)

You may generate a configuration utilizing a MSBP file to fill in the projects tab.

## Contributing

All configurations are stored in the [PyLibMS](https://github.com/AbdyyEee/PyLibMS/tree/main/lms/presets) repository. If
there are edits to a configuration that you wish to be the default preset, make a pull request with the configuration
changes.

## Getting Started

Configurations are written in `yaml`. At its core, the structure of a config is below:

```yaml
game: Game Name
nodes:
  global:
    branch: [ ... ]
    event: [ ... ]
  SceneOrHandlerName:
    branch: [ ... ]
    event: [ ... ]
```

Each top level key refers to a scene or handler container. In most cases, everything can go into `global`, however some
node IDs may collide with each other in some games, or be mapped to different IDs depending on the handler
(see [id overrides](#id_overrides)
below for more explanations). For simplicity, write everything in `global` until proven otherwise.

## Node Definition

Below is an example node showcasing the minimum requirements for a node definition to work.

Event node definition that plays a sound effect:

```yaml 
- id: 96
  name: PlaySE
  description: "Play a sound effect by its name in a group."
  parameter_type: string
  parameters:
    - name: name
      description: "Name of the sound effect."
```

- `id`: node specific condition/event ID value seen directly on the node. Determines which node to apply the definition
  to.
- `name`: the name to display on the node.
- `description` (optional): description to display in the **Nodes** tab.
- `parameter_type`: the parameter type (see list below).
- `parameters`: list of parameter names (must match the layout).

| Before                                    | After                                   |
|-------------------------------------------|-----------------------------------------|
| ![Before](../screenshots/docs/before.png) | ![After](../screenshots/docs/after.png) |

### Parameters & Overrides

Each parameter takes an optional `datatype` argument which overrides the original datatype at that location.

Below is an example of using `enum` to override a `uint32` parameter type and display a list of options.

```yaml
- id: 16
  name: MiiHasPhrase
  parameter_type: enum
  parameters:
    - name: phrase
      enum_members:
        0: Catchphrase
        1: Good_Phrase
        2: Nervous_Phrase
        3: Despond_Phrase
        4: Worried_Phrase
```

If the node has no parameters, you can omit the `parameters` key entirely. Ensure the parameter type is still defined.

![Enum Example](../screenshots/docs/enum_node.png)

The parameter type is listed under each node, but below is a description of what they do:

| `parameter_type` | Parameter Count | Alias      | Raw Layout                         |
|------------------|-----------------|------------|------------------------------------|
| `PARAM_32_0`     | 1               | `p32_0`    | `uint32`                           |
| `PARAM_16_16`    | 2               | `p16_16`   | `uint16`, `uint16`                 |
| `PARAM_16_8_8`   | 3               | `p16_8_8`  | `uint16`, `uint8`, `uint8`         |
| `PARAM_8_8_16`   | 3               | `p8_8_16`  | `uint8`, `uint8`, `uint16`         |
| `PARAM_8_8_8_8`  | 4               | `p8_8_8_8` | `uint8`, `uint8`, `uint8`, `uint8` |
| `STRING`         | 1               | `str`      | `string`                           |
| `ENUM`           | 1               | `p32_1`    | `uint32`                           |

Parameter datatype options (case-insensitive):

| `datatype` | Alias  | Description                                          |
|------------|--------|------------------------------------------------------|
| `UINT8`    | `u8`   | Unsigned 8-bit integer.                              |
| `UINT16`   | `u16`  | Unsigned 16-bit integer.                             |
| `UINT32`   | `u32`  | Unsigned 32-bit integer.                             |
| `INT8`     | `i8`   | Signed 8-bit integer.                                |
| `INT16`    | `i16`  | Signed 16-bit integer.                               |
| `INT32`    | `i32`  | Signed 32-bit integer.                               |
| `FLOAT32`  | `f32`  | 32-bit float.                                        |
| `STRING`   | `str`  | Text string (for `STRING` parameter types only).     |
| `BOOL`     | —      | Boolean.                                             |
| `ENUM`     | `enum` | Fixed list of options (defined with `enum_members`). |

> [!WARNING]
> Mismatching parameter types and overriding the wrong datatype will cause errors!

## `next_node_dependency`

Define `next_node_dependency: true` for nodes that rely on the outgoing child for its functionality. This will display
the text `depends on` in the editor.

## `id_overrides`

When the same node has different IDs across handlers/configs, define it once under `global` and map each name to the ID.

```yaml
- id: 3
  name: SetVariable
  id_overrides:
    SongDance: 2
    Touch: 2
  parameter_type: string
  parameters:
    - name: expression
```

`SetVariable` will display utilizing both SongDance and Touch configurations.

## Branch Specific Options

Branch nodes have specific data that is mentioned.

### `enum_options`

```yaml
- id: 4
  name: RandomChoice
  description: "Changes flow based on a random choice."
  parameter_type: p8_8_16
  enum_options:
    0: "$chance_1%"
    1: "$chance_2%"
    2: "$chance_3%"
    3: "else"
  parameters:
    - name: chance_1
      description: "Chance for the event to occur as a %."
    - name: chance_2
      description: "Chance for the event to occur as a %."
    - name: chance_3
      description: "Chance for the event to occur as a %."
```

Instead of "Case 0/1/2/3", `enum_options` displays a custom label for each case index. Prefix a parameter name with `$`
to insert the live value. The name must match what is defined under the `parameters` key.

![Random Choice](../screenshots/docs/random_choice.png)

### `case_format`

If a branch node has an arbitrary number of cases following a predictable pattern, `case_format` is the better
alternative to `enum_options`.

```yaml
- id: 1
  name: SwitchVariable
  parameter_type: string
  case_format: "$var == $case"
  parameters:
    - name: var
      description: "Variable to evaluate."
```

`$case` is replaced with the case index and `$var` inserts the live parameter value from the node.

> [!WARNING]
> You may only define one of `enum_options` and `case_format`, not both!

![Switch Node](../screenshots/docs/switch_node.png)


