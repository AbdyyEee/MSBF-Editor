# Overview & Usage Guide

<!-- TOC -->

* [Overview & Usage Guide](#overview--usage-guide)
    * [What is a MSBF file?](#what-is-a-msbf-file)
    * [Opening Files](#opening-files)
    * [Creating Files](#creating-files)
    * [Navigating Flowcharts](#navigating-flowcharts)
    * [Adding & Editing Nodes](#adding--editing-nodes)
        * [Node Context Menu](#node-context-menu)
            * [Settings](#settings)

<!-- TOC -->

MSBF Editor is a tool utilized for editing revision 3 `.msbf` files. This doc will cover general usage guide for the
editor.

## What is a MSBF file?

MSBF files dictate the flow of events within a scene and in-game actions such as prompting dialog, selecting options
in-game or setting story flag values. Essentially, a light scripting format utilized in conjunction with MSBT files.

## Opening Files

To open a MSBF file in the editor you may:

- `File > Open`
- `File > Open directory` (allows you to navigate a folder of files)
- Drag a file directly into the editor

Once a file is opened, you will be able to see the main flowchart renderer in the middle of the screen.

![overview_1.png](../screenshots/docs/overview_1.png)

## Creating Files

You may create files via `File > New`. The editor will prompt you for a directory to save the file, the endian and
encoding of the file. For 3DS games, utilize `Little` endian. Wii U games utilize `Big` endian. In most cases, the
encoding is `UTF-8`.

## Navigating Flowcharts

MSBF files store sequences of events in flowcharts. You may navigate to each flowchart by clicking the label in the top
right corner.

![overview_2.png](../screenshots/docs/overview_2.png)

The editor will select the entry node corresponding to that flowchart. You may rename flowcharts by double-clicking its
name in the list.

Clicking the circle icon next to the flowchart will hide it from view. Actions that select nodes in a hidden flowchart
will automatically make the flowchart visible.

<p align="center">
  <img src="../screenshots/docs/overview_3.png" alt="Overview" /><br>
  <sub>Flowchart <code>present_tool</code> is hidden. Clicking the circle again will make it visible.
</sub>
</p>

## Adding & Editing Nodes

MSBF files represent actions in the form of nodes. Below is a description of what each node does:

| Node Type | Description                                                    |
|-----------|----------------------------------------------------------------|
| `MESSAGE` | Displays a message from a MSBT/UMSBT file                      |
| `BRANCH`  | Branches to a different node depending on a specific condition |
| `EVENT`   | Executes a specific action or game event                       |
| `ENTRY`   | Starting point of a flowchart                                  |
| `JUMP`    | Jumps to a node in the current file or an external MSBF        |

Clicking a node will highlight it and display a context specific menu on the sidebar, allowing you to edit values that
belong to each node. By default, nodes are encoded. Encoded nodes display their raw values.

> [!NOTE]
> See the [preview](preview.md) and [configuration](config.md) guides to display MSBT text on nodes and enable node
> definitions for branch/event nodes.

Below is a description of what these raw values mean:

| Name           | Description                                                               |
|----------------|---------------------------------------------------------------------------|
| `msbt_index`   | Index of the MSBT file into a list of sources or game-specific mapping.   |
| `label_index`  | Index of the label in the MSBT file.                                      |
| `condition_id` | Game-specifc identifier into the function that processes the branch node. |
| `event_id`     | Game-specifc identifier into the function that processes the event node.  |
| `msbf_index`   | Index of the MSBF file into a list of sources or game-specific mapping.   |

![overview_4.png](../screenshots/docs/overview_4.png)

You may add new nodes to a flowchart the following ways:

- Dragging the pill shaped nodes under `Drag & Drop` directly into the editor.
- Right-clicking empty space to open the context menu, then clicking `Add Node...`.
- With the `Ctrl + Shift + N` hotkey.

This will create a node with no parent (commonly referred to as an "Orphaned" node).

![overview_5.png](../screenshots/docs/overview_5.png)

### Node Context Menu

Right-clicking any node will prompt a context menu of several actions, allowing you to do the following:

| Action                        | Description                                                                                                                    |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Add new parent...             | Adds a new node as the parent of the node selected.                                                                            |
| Add new child...              | Adds a new node as the child of the node selected (forbidden on branch and jump nodes).                                        |
| Link to node...               | Links the selected node to another one.                                                                                        |
| Unlink children...            | Unlinks all the nodes belonging to the selected node (this may cause graph corruption!).                                       |
| Duplicate node...             | Duplicates the node selected.                                                                                                  |
| Duplicate as child...         | Duplicates the node selected and adds it as a child (only available for message and event nodes)                               |
| Remove node...                | Removes a node from a flowchart.                                                                                               |
| Show shared references...     | Displays all the flowcharts the selected node is a part of (will only display if the node belongs to more than one flowchart.) |
| Show only connected events... | Display the connected events to this node.                                                                                     |

**Branch specific actions:**

| Action            | Description                                                                                                                    |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Add case...       | Adds a case to the branch.                                                                                                     |
| Add END           | Adds an END node to the branch.                                                                                                |
| Set case count... | Alters the case count of the branch. Adding cases will append END nodes. Truncation will only work if the tails are END nodes. |

**Jump specific actions:**

| Action            | Description                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------|
| Jump to target... | Selects the target node. If the node is an EXTERNAL jump, the editor will prompt to load that file. |

You may also double-click a jump node to select the target.

## Settings

Node related settings

| Setting               | Description                                                                                                                                                             |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Show node names       | Display the name on nodes. Disabling it will omit the MESSAGE/BRANCH/EVENT/JUMP/ENTRY text.                                                                             |
| Show node properties  | Display node properties on the node.                                                                                                                                    |
| Compress branch cases | When enabled, duplicate cases on branch nodes will merge. The case labels will reflect this change (i.e. shared case 1 and 2 go from `Case 1`, `Case 2` to `Case 1-2`). |

Display settings (under the `Display` menu):

| Setting                       | Description                                                                                                              |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| High refresh rate mode        | Unlocks refresh rate for the renderer. May cause instability and utilize more battery.                                   |
| Disable hardware acceleration | Disables hardware acceleration. Renderer is pushed onto the CPU, may cause instability and lag. Useful if crashes occur. |




