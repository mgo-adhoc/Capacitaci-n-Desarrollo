/** @odoo-module **/
import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class OkrTreeView extends Component {
    // le dice a owl que template usar para el componente
    static template = "p13n_okr.OkrTreeView";

    setup() {
        this.orm = useService("orm"); //cliente para hacer las queries
        this.action = useService("action"); // para navegar a formularios
        this.state = useState({ okrs: [], loading: true, expanded: {} }); // estado reactivo

        onWillStart(async () => {
            // carga los modelos con sus campos
            const okrs = await this.orm.searchRead(
                "okr.okr", [], ["id", "name", "level", "responsible_id", "date_start", "date_end"]
            );
            const objectives = await this.orm.searchRead(
                "okr.objective", [], ["id", "name", "okr_id", "progress", "responsible_id", "type_obj"]
            );
            const krs = await this.orm.searchRead(
                "okr.key_result", [], ["id", "name", "objective_id", "progress", "state", "current_value", "target_value", "weight"]
            );

            // hago que comience con todo el arbol expandido
            for (const obj of objectives) {
                obj.krs = krs.filter(kr => kr.objective_id && kr.objective_id[0] === obj.id);
            }
            for (const okr of okrs) {
                okr.objectives = objectives.filter(obj => obj.okr_id && obj.okr_id[0] === okr.id);
                this.state.expanded[`okr_${okr.id}`] = true;
            }
            this.state.okrs = okrs;
            this.state.loading = false;
        });
    }

    // alterna la expansion de un nodo, osea lo abro y cierro
    toggle(key) {
        this.state.expanded[key] = !this.state.expanded[key];
    }

    // devuelve true/false
    isOpen(key) {
        return !!this.state.expanded[key];
    }

    // navega a la vista form de cada modelo usando el action
    openRecord(model, id) {
        this.action.doAction({
            type: "ir.actions.act_window",
            res_model: model,
            views: [[false, "form"]],
            res_id: id,
            target: "current",
        });
    }

    // devuelve la clase de boostrap segun el estado del KR
    stateClass(state) {
        return { done: "bg-success", active: "bg-warning text-dark", draft: "bg-secondary", cancelled: "bg-danger" }[state] || "bg-secondary";
    }
}

// registra el componente en el registry para que pueda ser llamado desde el XML
registry.category("actions").add("p13n_okr.okr_tree_view", OkrTreeView);
