from collections import Counter
from enum import StrEnum

from lms.flowchart.definitions.node import (
    LMS_BranchNode,
    LMS_EntryNode,
    LMS_EventNode,
    LMS_JumpNode,
    LMS_MessageNode,
)
from lms.message.tag.lms_tag import LMS_FieldMap
from lms.titleconfig.definitions.nodes import NodeConfig

from msbf_editor.flowchart_data import FlowchartData


class GraphElement(StrEnum):
    NODE = "node"
    EDGE = "edge"


class NodeType(StrEnum):
    MESSAGE = "message"
    BRANCH = "branch"
    EVENT = "event"
    ENTRY = "entry"
    JUMP = "jump"
    END = "end"


def msbf_to_dict(
    flow_data: FlowchartData,
    hidden_entries: set[LMS_EntryNode],
    compress_branches: bool,
) -> list[dict]:
    graph = []
    node_references = Counter(
        node.id for entry in flow_data.msbf.flowcharts.values() for node in entry
    )

    # Nodes to skip:
    hidden_nodes = set()
    if hidden_entries:
        visible = {
            node
            for entry in flow_data.msbf.flowcharts.values()
            if entry not in hidden_entries
            for node in entry
        }
        hidden = {node for entry in hidden_entries for node in entry}
        hidden_nodes = hidden - visible

    for node in flow_data.msbf:
        if node in hidden_nodes:
            continue

        node_id = node.id

        next_node_dependency = False
        references = node_references[node_id]
        match node:
            case LMS_MessageNode():
                try:
                    msbt = node.msbt
                except Exception:
                    msbt = None

                valid_entry = msbt is not None and 0 <= node.label_index < len(msbt)

                if valid_entry:
                    properties = {"label": msbt[node.label_index].name}
                    if node.uses_msbt_override:
                        properties |= {"msbt": flow_data.msbt_override_name}
                    else:
                        properties |= {"msbt": node.msbt_name}
                else:
                    properties = {
                        "msbt_index": node.msbt_index,
                        "label_index": node.label_index,
                    }

                graph.append(
                    {
                        "type": GraphElement.NODE,
                        "node_type": NodeType.MESSAGE,
                        "id": node_id,
                        "data": {
                            "references": references,
                            "text": "" if not valid_entry else node.message.text,
                            "properties": properties,
                        },
                    }
                )
            case LMS_BranchNode():
                graph.append(
                    {
                        "type": GraphElement.NODE,
                        "node_type": NodeType.BRANCH,
                        "id": node_id,
                        "data": {
                            "name": node.definition.name
                            if node.definition is not None
                            else None,
                            "references": references,
                            "properties": _format_node_properties(node),
                        },
                    }
                )

                if compress_branches and None in node.branches.values():
                    graph.append(
                        {
                            "type": GraphElement.NODE,
                            "id": f"end_{node_id}",
                            "node_type": NodeType.END,
                            "data": {},
                        }
                    )

                for case_option in node.get_case_options(compress_branches):
                    case_ids, case_label, branch = (
                        case_option.cases,
                        case_option.label,
                        case_option.node,
                    )

                    if branch is None:
                        if not compress_branches:
                            case_id = target = f"end_{node_id}_{case_ids[0]}"
                            graph.append(
                                {
                                    "type": GraphElement.NODE,
                                    "id": case_id,
                                    "node_type": NodeType.END,
                                    "data": {},
                                }
                            )
                        else:
                            target = f"end_{node_id}"
                    else:
                        target = str(branch.id)

                    graph.append(
                        {
                            "type": GraphElement.EDGE,
                            "source": node_id,
                            "target": target,
                            "data": {"value": case_label, "virtual": branch is None},
                        }
                    )
                continue

            case LMS_EventNode():
                if node.definition is not None:
                    next_node_dependency = node.definition.next_node_dependency

                graph.append(
                    {
                        "type": GraphElement.NODE,
                        "node_type": NodeType.EVENT,
                        "id": node_id,
                        "data": {
                            "name": node.definition.name
                            if node.definition is not None
                            else None,
                            "references": references,
                            "properties": _format_node_properties(node),
                        },
                    }
                )
            case LMS_EntryNode():
                graph.append(
                    {
                        "type": GraphElement.NODE,
                        "node_type": NodeType.ENTRY,
                        "id": node_id,
                        "data": {"name": flow_data.msbf.flowchart_names[node]},
                    }
                )
            case LMS_JumpNode():
                external_jump = False
                if node.next_node is None:
                    properties = {
                        "msbf_index": node.msbf_index,
                        "next_node_id": node.next_node_id,
                    }
                else:
                    # Check local jump -> Resolved external jump to an external MSBF -> Unresolved external jump
                    if node.msbf_index is None or node.msbf is flow_data.msbf:
                        properties = {
                            "next": flow_data.msbf.flowchart_names[node.next_node]
                        }
                    elif node.msbf is not None:
                        external_jump = True
                        properties = {
                            "msbf_file": node.msbf_name,
                            "next": node.msbf.flowchart_names[node.next_node],
                        }
                    else:
                        properties = {
                            "msbf_index": node.msbf_index,
                            "next_node_id": node.next_node_id,
                        }

                graph.append(
                    {
                        "type": GraphElement.NODE,
                        "node_type": NodeType.JUMP,
                        "id": node_id,
                        "data": {
                            "external_jump": external_jump,
                            "references": references,
                            "properties": properties,
                        },
                    }
                )
                continue

        if node.next_node is not None:
            graph.append(
                {
                    "type": GraphElement.EDGE,
                    "source": node_id,
                    "target": str(node.next_node.id),
                    "data": {
                        "value": "depends on" if next_node_dependency else "",
                        "virtual": False,
                    },
                }
            )

    return graph


def _format_node_properties(node: LMS_BranchNode | LMS_EventNode):
    id_property = "condition_id" if isinstance(node, LMS_BranchNode) else "event_id"

    properties = {id_property: getattr(node, id_property)}
    match node.parameter_value:
        case LMS_FieldMap():
            for field in node.parameter_value:
                properties[field.name] = str(field.value)
        case int() | str():
            properties["param"] = node.parameter_value
        case _:
            for i, value in enumerate(node.parameter_value):
                properties[f"param {i}"] = str(value)

    return properties


def _get_name_from_node(
    node: LMS_BranchNode | LMS_EventNode, config: NodeConfig | None
):
    if config is None:
        return None

    id_attr = "condition_id" if isinstance(node, LMS_BranchNode) else "event_id"
    definition = config.get_definition_by_id(
        getattr(node, id_attr), node.type, node.parameter_type
    )

    print(definition)
    if definition is None:
        return None

    return definition.name
