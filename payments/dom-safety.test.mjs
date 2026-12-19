import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

// index.html markup plus app.js (its main script, loaded from the same site).
const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8') + '\n' + readFileSync(new URL('../app.js', import.meta.url), 'utf8');
const extract = name => {
    const start = html.indexOf('        function ' + name + '(');
    assert.ok(start >= 0, name + ' exists');
    const end = html.indexOf('\n        }', start);
    return html.slice(start, end + 10);
};
const payload = '<img src=x onerror="alert(1)">&\'"';
const elements = new Map();
const element = () => ({
    textContent: '', innerHTML: '', value: '', classList: { add() {}, remove() {} },
    replaceChildren(...children) { this.children = children; }
});
const document = {
    getElementById(id) {
        if (!elements.has(id)) elements.set(id, element());
        return elements.get(id);
    },
    createElement: element,
    createTextNode(text) { return { textContent: text }; }
};
const state = {code: 'NY', name: 'New York', statute: 'Trade secrets',
    limitation: 'Three years', eSignStatute: 'E-SIGN', venue: 'New York', rider: 'Rider'};
const context = vm.createContext({
    document, contractMode: 'omnibus', userDomicileSelect: {value: payload},
    SNDAModeC: {deactivate() {}}, getSelectedStateObj: () => state,
    US_STATES_LEGAL_DB: [state], stateGridSearchInput: {value: ''},
    exhibitBSearchInput: {value: ''}, renderFiftyStatePills() {},
    renderExhibitBTable() {}, updateLiveCryptographicHash() {}
});
vm.runInContext(extract('showStatusMessage') + '\n' + extract('syncJurisdictionUI'), context);
for (const type of ['info', 'success', 'warning', 'error']) {
    context.message = payload;
    context.messageType = type;
    vm.runInContext('showStatusMessage(message, messageType)', context);
    const box = elements.get('checkoutStatusBox');
    assert.equal(box.children[1].textContent, payload, 'Status message must remain text');
    assert.equal(box.innerHTML, '', 'Status message must not be parsed as markup');
}
vm.runInContext('syncJurisdictionUI()', context);
assert.equal(elements.get('governingLawDomicile').textContent, payload);
assert.ok(!elements.get('dynamicGoverningLawBox').innerHTML.includes(payload));
context.userDomicileSelect.value = '';
vm.runInContext('syncJurisdictionUI()', context);
assert.equal(elements.get('governingLawDomicile').textContent, '[SELECTED HOME FORUM / ALL 50 U.S. STATES]');
console.log('Passed: status and domicile values remain text, including hostile markup and empty fallback.');
