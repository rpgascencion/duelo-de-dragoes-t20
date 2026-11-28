import { ligarCompatV14 } from "./compat-v14.mjs";

const MODULE_ID = "duelo-de-dragoes-t20";

Hooks.once("init", () => {
	ligarCompatV14();
	console.log(`${MODULE_ID} | Revista Tormenta20: Duelo de Dragões carregada (Foundry v${game.release?.generation ?? "?"})`);
});
