export const state = ({stage}) => ({
  "start": "Review evidence",
  "no": "Keep private",
  "yes": "Approve contribution",
  "work": "Prepare cited diff",
  "check": "Merge accepted proposal",
  "done": "Publish reviewed change",
  "failed": "Check unsuccessful"
})[stage];
export const group = ({stage}) => stage === "done" ? "Complete" :
  ["no","failed"].includes(stage) ? "Other path" : "In progress";
export const colors = {"In progress":"blue","Other path":"orange",Complete:"teal"};
export const step = (action, from, to) => ({
  Revise: "Changes requested",
  Gate: to.editorApproved ? "editorApproved" : "otherwise",
  Work: "proceed", Check: "check result",
  Finish: to.checked ? "pass" : "fail", Stop: "end",
})[action];
