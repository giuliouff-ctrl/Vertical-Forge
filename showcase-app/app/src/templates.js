// Built-in checklist templates (versioned, INV-02). Customers add their own in production.
export const TEMPLATES = [
  { id: "warehouse", version: 2, name: { en: "Warehouse", it: "Magazzino", de: "Lager", es: "Almacén" }, items: [
    { id: "w1", text: { en: "Emergency exits clear and signed", it: "Uscite di emergenza libere e segnalate", de: "Notausgänge frei und gekennzeichnet", es: "Salidas de emergencia libres y señalizadas" } },
    { id: "w2", text: { en: "Racking secured and load signs visible", it: "Scaffalature ancorate e portate indicate", de: "Regale gesichert, Traglast sichtbar", es: "Estanterías ancladas y carga indicada" } },
    { id: "w3", text: { en: "Fire extinguishers inspected", it: "Estintori controllati", de: "Feuerlöscher geprüft", es: "Extintores revisados" } },
    { id: "w4", text: { en: "Forklift operators wear PPE", it: "Carrellisti con DPI", de: "Staplerfahrer tragen PSA", es: "Operadores de carretilla con EPI" } },
  ] },
];
