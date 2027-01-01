let graph;
let widget;
let nodeNamesVisible = true;
let nodePropertiesVisible = true;
let resetViewportOnNextLoad = false;
let actionsProhibited = false;
let isDeleting = false;

const MINIMUM_SCALE = 0.30
const MAXIMUM_SCALE = 0.50
const GRAPH_FIT_PADDING = 40;
const GRAPH_FIT_MAX_SCALE = 1;

const TEXT_WRAP = 80;
const BORDER_WIDTH = 40
const BORDER_CHAR = "-";

const WHITELISTED_PROPERTIES = new Set(['condition_id', 'event_id', 'next']);

function highlightDropTarget(x, y) {
    d3.selectAll('.drop-target').classed('drop-target', false);

    if (x == null || y == null) {
        return;
    }

    const node_id = getNodeIDAtPoint(x, y);
    const node = graph.g?.node(node_id);

    if (!node) {
        return;
    }

    const classes = node.class.split(' ');
    if (!classes.includes("jump")) {
        d3.select(`#n${node_id}`).classed('drop-target', true);
    }
}

function getNodeIDAtPoint(x, y) {
    const node = document.elementFromPoint(x, y)?.closest('g.node');
    const node_id = node?.id ? parseInt(node.id.slice(1), 10) : null;
    return Number.isNaN(node_id) ? null : node_id;
}

function getNodeLabel(node) {
    const node_type = nodeNamesVisible ? node.node_type.toUpperCase() + ' ' : '';
    const reference_message = node.data.references > 1 ? `<${node.data.references} shared flowcharts>` : "";

    const hasDefinition = Boolean(node.data.name);
    let label = "";

    switch (node.node_type) {
        case "message":
            label = `${node_type}#${node.id} ${reference_message}`
            break;
        case "branch":
        case "event":
            if (hasDefinition && nodeNamesVisible) {
                label = `${node.data.name} #${node.id} ${reference_message}`;
            } else {
                label = `${node_type}#${node.id} ${reference_message}`;
            }
            break;
        case "entry":
            label = `${node.data.name}`
            break;
        case "jump":
            label = `${node_type}#${node.id} ${reference_message}`;
            if (node.data.external_jump) {
                label = `EXTERNAL ${label}`;
            }
            break;
        case "end":
            label = "END";
            break;
    }

    if (node.data.properties) {
        let i = 0;
        let hasMore = false;
        for (const [key, value] of Object.entries(node.data.properties)) {
            if (hasDefinition && (key === "condition_id" || key == "event_id")) {
                continue;
            }
            const isWhitelisted = WHITELISTED_PROPERTIES.has(key);
            if (!isWhitelisted && (!nodePropertiesVisible || i >= 5)) {
                continue
            } else {
                const valueStr = typeof value === 'number' ? value.toFixed(6).replace(/\.?0*$/, '') : value;
                label += `\n${key}: ${valueStr}`;
            }
            i++;
        }
    }
    // Inline MSBT text displayed on the node label
    if (node.data.text) {
        label += `\n\n${BORDER_CHAR.repeat(BORDER_WIDTH)}\n`
        label += `${wrapMessageText(node.data.text, TEXT_WRAP)}\n`;
        label += BORDER_CHAR.repeat(BORDER_WIDTH);
    }

    return label;
}

const wrapMessageText = (text, maxLineLength) => {
    const words = text.replace(/[\r\n]+/g, ' ').split(' ');
    let lineLength = 0;

    return words.reduce((result, word) => {
        if (lineLength + word.length >= maxLineLength) {
            lineLength = word.length;
            return result + `\n${word}`;
        } else {
            lineLength += word.length + (result ? 1 : 0);
            return result ? result + ` ${word}` : `${word}`;
        }
    }, '');
}

function handleNodeContextMenu(id) {
    const actions = [];

    const node_id = parseInt(id, 10);
    const node = graph.g.node(id);
    const prevNodes = [...(new Set(graph.g.inEdges(id).filter(e => !graph.g.edge(e).virtual).map(e => parseInt(e.v, 10))))];
    const nextNodes = [...(new Set(graph.g.outEdges(id).filter(e => !graph.g.edge(e).virtual).map(e => parseInt(e.w, 10))))];
    const classes = node.class.split(' ');

    const addAction = (name, fn) => actions.push({
        title: name, action: () => {
            setTimeout(fn, 60)
        }
    });

    if (!actionsProhibited) {
        if (node_id >= 0) {
            if (classes.includes('jump')) {
                addAction('Jump to target...', () => widget.nodeJumpToTarget(node_id));
                actions.push({divider: true});
            }

            if (!classes.includes('entry')) {
                addAction('Add new parent...', () => widget.addParent(node_id));
            }

            if (classes.includes('branch')) {
                addAction('Add case... (Ctrl+Shift+N)', () => widget.addCaseToBranch(node_id));
                addAction('Add END...', () => widget.addEndToBranch(node_id));
                addAction('Set case count...', () => widget.setCaseCount(node_id));
            } else if (!classes.includes('jump')) {
                addAction('Add new child... (Ctrl+Shift+N)', () => widget.addChild(node_id));
                if (nextNodes.length) {
                    addAction('Unlink children...', () => widget.unlink(node_id));
                } else {
                    addAction('Link to node...', () => widget.link(node_id));
                }
            }

            if (!classes.includes('entry')) {
                actions.push({divider: true});
                addAction('Duplicate node... (Ctrl+D)', () => widget.duplicate(node_id, false));
                if (!classes.includes('branch') && !classes.includes('jump')) {
                    addAction('Duplicate as child... (Ctrl+Shift+D)', () => widget.duplicate(node_id, true))
                }
            }
        }

        actions.push({divider: true});
        if (classes.includes('entry')) {
            addAction('Remove entry... (Backspace/Del)', () => widget.removeEntry(node_id));
        } else {
            addAction('Remove node... (Backspace/Del)', () => widget.removeNode(node_id));
        }
        actions.push({divider: true});
    }

    if (node.references > 1) {
        addAction('Show shared references...', () => widget.displaySharedReferences(node_id));
        actions.push({divider: true});
    }

    if (graph.persistentWhitelist) {
        addAction('Show all events', () => graph.renderOnlyConnected());
    } else {
        addAction('Show only connected events', () => graph.renderOnlyConnected(id));
    }

    return actions;
}

function handleBackgroundContextMenu() {
    const actions = [];

    const addAction = (name, fn) => actions.push({
        title: name, action: () => {
            setTimeout(fn, 60)
        }
    });

    if (!actionsProhibited) {
        addAction('Add node... (Ctrl+Shift+N)', () => widget.addNode());
    }

    return actions;
}

class Renderer {
    constructor() {
        this.svg = d3.select('svg');
        this.svgGroup = d3.select('svg g');

        this.nodeWhitelist = null;

        this.zoom = d3.behavior.zoom();

        // Uncap the framerate by default (QWebEngine by default is fixed at 60hz unless overwritten with a flag)
        // Which display refresh rate to utilized is determined by the user
        this.transformFrameInterval = 0;

        this.lastTransformFrame = 0;
        this.transformFramePending = false;

        this.lastZoomEventStart = null;
        this.svg.call(this.zoom.on('zoom', () => this.scheduleTransformUpdate()));
        this.svg.call(this.zoom.on('zoomstart', () => this.lastZoomEventStart = new Date()));

        // Reset selection on click.
        // Unfortunately we need to do some extra work to determine whether the click event is caused
        // by zooming or is a simple click.
        this.svg.on('click', () => {
            // The zoom lasted more than 100 ms, so it's likely a zoom.
            if ((new Date() - this.lastZoomEventStart) >= 100) {
                return;
            }
            this.clearSelection();
        });

        this.svg.on('contextmenu', () => {
            if (!graph.g) {
                return;
            }
            d3.contextMenu(handleBackgroundContextMenu).call(this.svg.node());
            ;
        });
    }

    getSelection() {
        const selected = d3.select('.selected');
        return selected.empty() ? -1 : parseInt(selected.attr('id').slice(1), 10);
    }

    clearSelection() {
        widget.emitEventSelectedSignal(-1);
        this.clearSelectionWithoutEmittingSignal();
    }

    clearSelectionWithoutEmittingSignal() {
        const selected = this.getSelection();
        if (selected !== -1) {
            const node = graph.g.node(selected);
            if (node) {
                node.class = node.class.replace(/\bselected\b/, '');
            }
        }
        for (const cl of ['selected', 'selected-in-edge', 'selected-out-edge', 'selected-in-edge-label', 'selected-out-edge-label']) {
            d3.selectAll('.' + cl).classed(cl, false);
        }
    }

    select(id, g) {
        if (String(id).startsWith('end')) {
            return;
        }
        this.clearSelectionWithoutEmittingSignal();
        d3.select(`#n${id}`).classed('selected', true);
        g.node(id).class += ' selected';
        g.inEdges(id).forEach((e) => {
            d3.selectAll(`.edge-${e.v}-${e.w}`).classed('selected-in-edge', true);
            d3.select(`#label-${e.name}`).classed('selected-in-edge-label', true);
        });
        g.outEdges(id).forEach((e) => {
            d3.selectAll(`.edge-${e.v}-${e.w}`).classed('selected-out-edge', true);
            d3.select(`#label-${e.name}`).classed('selected-out-edge-label', true);
        });
        widget.emitEventSelectedSignal(parseInt(id, 10));
    }

    getElement(id) {
        const element = d3.select(`#n${id}`);
        return element.empty() ? null : element;
    }

    scrollTo(id, center = false, duration = 500) {
        const element = this.getElement(id);
        if (!element) {
            return false;
        }
        const t = d3.transform(element.attr('transform'));
        const [x, y] = t.translate;
        const scale = this.zoom.scale();
        const newY = y * -scale + (center ? (window.innerHeight / 2) : 60);
        this.svg.transition().duration(duration)
            .call(this.zoom.translate([x * -scale + window.innerWidth / 2, newY]).event);
        return true;
    }

    // Backported from TOTK Event Editor
    fitToContent(padding = GRAPH_FIT_PADDING) {
        const svgNode = this.svg.node();
        const groupNode = this.svgGroup.node();
        if (!svgNode || !groupNode) {
            return false;
        }

        let bbox;
        try {
            bbox = groupNode.getBBox();
        } catch (error) {
            return false;
        }

        const svgWidth = svgNode.clientWidth || window.innerWidth;
        const svgHeight = svgNode.clientHeight || window.innerHeight;
        if (!bbox || bbox.width <= 0 || bbox.height <= 0 || svgWidth <= 0 || svgHeight <= 0) {
            this.zoom.scale(1);
            this.zoom.translate([padding / 2, padding / 2]);
            this.updateTransform();
            return false;
        }

        const availableWidth = Math.max(1, svgWidth - (padding * 2));
        const availableHeight = Math.max(1, svgHeight - (padding * 2));
        const scale = Math.max(
            MINIMUM_SCALE,
            Math.min(MAXIMUM_SCALE, availableWidth / bbox.width, availableHeight / bbox.height));
        const graphCenterX = bbox.x + (bbox.width / 2);
        const graphCenterY = bbox.y + (bbox.height / 2);
        const nextTranslate = [
            (svgWidth / 2) - (graphCenterX * scale),
            (svgHeight / 2) - (graphCenterY * scale),
        ];

        this.svg.interrupt();
        this.zoom.scale(scale);
        this.zoom.translate(nextTranslate);
        this.updateTransform();
        return true;
    }

    render(g, transitionMs = 500) {
        const visibleGraph = new graphlib.Graph({multigraph: true});
        visibleGraph.setGraph({});

        if (transitionMs) {
            visibleGraph.graph().transition = (selection) => {
                return selection.transition().duration(transitionMs);
            };
        }

        for (const v of g.nodes()) {
            if (!this.nodeWhitelist || this.nodeWhitelist.has(v)) {
                visibleGraph.setNode(v, g.node(v));
            }
        }
        for (const e of g.edges()) {
            if (!this.nodeWhitelist || this.nodeWhitelist.has(e.v)) {
                visibleGraph.setEdge(e, g.edge(e));
            }
        }

        const render = dagreD3.render();
        this.svgGroup.call(render, visibleGraph);
        this.svgGroup.selectAll('.node')
            .on('click', (id) => {
                this.select(id, g);
                d3.event.stopPropagation();
            })
            .on('dblclick', (id) => {
                if (actionsProhibited) {
                    d3.event.stopPropagation();
                    return;
                }
                const node = g.node(id);
                const classes = node.class.split(' ');

                if (classes.includes("jump")) {
                    widget.nodeJumpToTarget(parseInt(id, 10));
                }

                d3.event.stopPropagation();
            })
            .on('contextmenu', d3.contextMenu(handleNodeContextMenu));
    }

    setScale(scale) {
        this.zoom.scale(scale);
        this.updateTransform();
    }

    setTranslate(translate) {
        this.zoom.translate(translate);
        this.updateTransform();
    }

    setFrameRateLimit(frameRate) {
        const rate = Number(frameRate);
        if (Number.isFinite(rate) && rate > 0) {
            this.transformFrameInterval = 1000 / rate;
        }
    }

    scheduleTransformUpdate() {
        if (this.transformFramePending) {
            return;
        }

        this.transformFramePending = true;
        const update = () => {
            const now = performance.now();
            const remaining = this.transformFrameInterval - (now - this.lastTransformFrame);

            if (remaining > 0) {
                setTimeout(() => requestAnimationFrame(update), remaining);
                return;
            }

            this.lastTransformFrame = now;
            this.transformFramePending = false;
            this.updateTransform();
        };

        requestAnimationFrame(update);
    }

    updateTransform() {
        this.svgGroup.attr('transform', `translate(${this.zoom.translate()})scale(${this.zoom.scale()})`);
    }
}

class Graph {
    constructor() {
        this.g = null;
        this.data = null;
        this.renderer = new Renderer();
        this.persistentWhitelist = null;
    }

    update(data) {
        this.data = data;
        this.g = new graphlib.Graph({multigraph: true});
        this.g.setGraph({});

        for (const entry of data) {
            if (entry.type === 'node') {
                this.g.setNode(entry.id, {
                    label: getNodeLabel(entry),
                    'class': entry.node_type,
                    id: `n${entry.id}`,
                    idx: entry.id,
                    name: entry.data.name,
                    references: entry.data.references,
                });
            } else if (entry.type === 'edge') {

                this.g.setEdge(entry.source, entry.target, {
                    label: entry.data.value ?? "",
                    'class': `edge-${entry.source}-${entry.target}`,
                    virtual: !!entry.data.virtual,
                }, `edge-${entry.source}-${entry.target}-${entry.data.case_id}`);
            }
        }
    }

    refresh() {
        if (this.data && Object.keys(this.data).length > 0) {
            this.update(this.data);
        }
    }

    render(transitionMs) {
        if (this.persistentWhitelist) {
            this.renderer.nodeWhitelist = new Set(this.g.nodes()
                .map(idx => this.g.node(idx))
                .filter(node => this.persistentWhitelist.has(node.id))
                .map(node => node.idx.toString())
            );
        } else {
            this.renderer.nodeWhitelist = null;
        }

        this.renderer.render(this.g, transitionMs);
    }

    renderOnlyConnected(v) {
        const selected = this.renderer.getSelection();
        this.persistentWhitelist = this.findNodeComponent(v);
        this.render();
        if (v != null) {
            setTimeout(() => this.renderer.scrollTo(v), 500);
        } else if (selected !== -1) {
            setTimeout(() => this.renderer.scrollTo(selected), 500);
        }
    }

    /// Returns a set of connected events: {"Event123", "Event125", "EntryPoint", ...}
    findNodeComponent(v) {
        const components = graphlib.alg.components(this.g);
        const c = components.find((component) => component.includes(v));
        if (!c) {
            return null;
        }
        return new Set(c.map(idx => this.g.node(idx).id));
    }
}

graph = new Graph();

document.body.addEventListener('keydown', (event) => {
    if (!graph.g) {
        return;
    }
    const key = event.key; // "ArrowRight", "ArrowLeft", "ArrowUp", or "ArrowDown"

    if (key === 'Escape') {
        graph.renderer.clearSelection();
        return;
    }

    // Handle zoom
    if (event.ctrlKey) {
        let scaleMultiplier = 1;
        if (key === 'ArrowUp')
            scaleMultiplier = 1.1;
        else if (key === 'ArrowDown')
            scaleMultiplier = 0.9;
        graph.renderer.setScale(graph.renderer.zoom.scale() * scaleMultiplier);
        if (scaleMultiplier !== 1)
            return;
    }

    const selected = graph.renderer.getSelection();
    const classes = selected !== -1 ? graph.g.node(selected).class.split(" ") : [];

    if (event.ctrlKey && event.shiftKey && key.toLowerCase() == "n") {
        if (selected === -1) {
            widget.addNode();
        } else {
            if (classes.includes("branch")) {
                widget.addCaseToBranch(selected)
            } else if (!classes.includes("jump")) {
                widget.addChild(selected)
            }
        }
        return;
    }

    // Handle translate / navigation
    if (selected === -1) {
        let vDirection = 0;
        let hDirection = 0;
        switch (key) {
            case 'ArrowUp':
                vDirection = 1;
                break;
            case 'ArrowDown':
                vDirection = -1;
                break;
            case 'ArrowLeft':
                hDirection = 1;
                break;
            case 'ArrowRight':
                hDirection = -1;
                break;
        }
        const [x, y] = graph.renderer.zoom.translate();
        graph.renderer.setTranslate([x + 100 * hDirection, y + 100 * vDirection]);
        return;
    }

    if (key === 'ArrowUp' || key === 'ArrowDown') {
        const nodes = key === 'ArrowUp' ? graph.g.predecessors(selected) : graph.g.successors(selected);
        if (nodes.length > 0) {
            graph.renderer.scrollTo(nodes[0], true, 500);
            graph.renderer.select(nodes[0], graph.g);
        }
    }

    if (key.toLowerCase() === "backspace" || key.toLowerCase() === "delete") {
        if (classes.includes("entry")) {
            widget.removeEntry(selected)
        } else {
            widget.removeNode(selected)
        }
        return;
    }

    if (event.ctrlKey && key.toLowerCase() === "d") {
        if (event.shiftKey) {
            if (classes.includes("message") || classes.includes("event")) {
                widget.duplicate(selected, true);
            }
        } else if (!classes.includes("entry")) {
            widget.duplicate(selected, false);
        }
        return;
    }
});

new QWebChannel(qt.webChannelTransport, (channel) => {
    widget = channel.objects.widget;
    widget.screenRefreshRateChanged.connect((refreshRate) => {
        graph.renderer.setFrameRateLimit(refreshRate);
    });

    function select(id) {
        if (graph.persistentWhitelist) {
            graph.renderOnlyConnected(id.toString());
            graph.renderer.select(id, graph.g);
        } else {
            graph.renderer.setScale(1);
            graph.renderer.select(id, graph.g);
            graph.renderer.scrollTo(id);
            setTimeout(() => graph.renderer.scrollTo(id), 500);
        }
    }

    function load(cb) {
        widget.getJson((stringData) => {
            if (!stringData) {
                return;
            }

            const data = JSON.parse(stringData);
            graph.update(data);
            graph.render(resetViewportOnNextLoad ? 0 : 500);

            if (resetViewportOnNextLoad) {
                graph.renderer.fitToContent();
                resetViewportOnNextLoad = false;
            }

            const selected = graph.renderer.getSelection();
            if (selected !== -1 && !isDeleting) {
                graph.renderer.scrollTo(selected);
            }
            widget.emitReloadedSignal();
            if (cb) {
                cb(data);
            }
            isDeleting = false;
        });
    }

    widget.flowDataChanged.connect(() => {
        load(() => {
        });
    });

    widget.fileLoaded.connect(() => {
        graph.persistentWhitelist = null;
        graph.renderer.clearSelection();
        resetViewportOnNextLoad = true;
    });

    widget.selectRequested.connect((id) => {
        select(id);
    });

    widget.nodeNameVisibilityChanged.connect((visible) => {
        const previousValue = nodeNamesVisible;
        nodeNamesVisible = visible;
        if (!graph.g) {
            return;
        }
        if (visible !== previousValue) {
            graph.refresh();
            graph.render();
        }
    });

    widget.nodePropertiesVisibilityChanged.connect((visible) => {
        const previousValue = nodePropertiesVisible;
        nodePropertiesVisible = visible;
        if (!graph.g) {
            return;
        }
        if (visible !== previousValue) {
            graph.refresh();
            graph.render();
        }
    });

    widget.actionProhibitionChanged.connect((value) => {
        actionsProhibited = value;
    });

    widget.emitReadySignal();
    load();
});
