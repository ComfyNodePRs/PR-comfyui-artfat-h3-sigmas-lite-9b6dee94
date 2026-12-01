// Artfat H3 Sigmas (Lite): the sigmas field follows model_type + steps; editing it switches steps to manual.
import { app } from "../../scripts/app.js";

const GRIDS = {
    "H3-Image": { "4": [1, 0.923077, 0.571429, 0.333333, 0], "6": [1, 0.9675, 0.8875, 0.75, 0.5328, 0.232, 0],
        "8": [1, 0.984753, 0.967905, 0.951688, 0.925372, 0.881923, 0.810083, 0.528718, 0] },
    "H3 video checkpoint": { "4": [1, 0.923077, 0.571429, 0.333333, 0], "6": [1, 0.979137, 0.957094, 0.925372, 0.857976, 0.622506, 0],
        "8": [1, 0.984753, 0.967905, 0.951688, 0.925372, 0.881923, 0.810083, 0.528718, 0] },
};
const W = (n, name) => n.widgets?.find((w) => w.name === name);

function sync(node) {
    const st = W(node, "steps"), mt = W(node, "model_type"), sg = W(node, "sigmas");
    if (!st || !mt || !sg || st.value === "manual") return;
    const g = GRIDS[mt.value]?.[st.value];
    if (g) { sg.value = g.join(", "); node.setDirtyCanvas(true, true); }
}

app.registerExtension({
    name: "Artfat.H3SigmasLite",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== "ArtfatH3SigmasLite") return;
        const created = nodeType.prototype.onNodeCreated;
        nodeType.prototype.onNodeCreated = function () {
            created?.apply(this, arguments);
            const node = this;
            for (const name of ["model_type", "steps"]) {
                const w = W(node, name), cb = w?.callback;
                if (w) w.callback = function () { const r = cb?.apply(this, arguments); sync(node); return r; };
            }
            const sg = W(node, "sigmas"), scb = sg?.callback;
            if (sg) sg.callback = function (v) {
                const r = scb?.apply(this, arguments);
                const st = W(node, "steps"), g = GRIDS[W(node, "model_type")?.value]?.[st?.value];
                const same = g && String(v).split(/[,\s;]+/).filter(Boolean).map(Number).join() === g.join();
                if (st && st.value !== "manual" && !same) st.value = "manual";
                return r;
            };
            setTimeout(() => { if (!String(W(node, "sigmas")?.value || "").trim()) sync(node); }, 50);
        };
    },
});
