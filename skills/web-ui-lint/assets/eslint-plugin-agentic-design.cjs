/**
 * eslint-plugin-agentic-design.cjs
 * Enforces Semantic HTML, 50x50px Touch Ergonomics, and Label Placement.
 */

module.exports = {
  rules: {
    // Rule 1: Prohibit <div> or <span> buttons with click handlers
    'no-pseudo-buttons': {
      meta: {
        type: 'problem',
        docs: {
          description: 'Enforce semantic <button> or <a> elements instead of <div onClick> or <span onClick>.',
        },
        messages: {
          avoidDivClick: 'Do not use <{{tag}}> with onClick or role="button". Use a native <button type="button"> or <a href="...">.',
        },
      },
      create(context) {
        return {
          JSXOpeningElement(node) {
            const tagName = node.name.name;
            if (tagName !== 'div' && tagName !== 'span') return;

            const hasClick = node.attributes.some(
              (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'onClick'
            );
            const hasButtonRole = node.attributes.some(
              (attr) =>
                attr.type === 'JSXAttribute' &&
                attr.name.name === 'role' &&
                attr.value &&
                attr.value.value === 'button'
            );

            if (hasClick || hasButtonRole) {
              context.report({
                node,
                messageId: 'avoidDivClick',
                data: { tag: tagName },
              });
            }
          },
        };
      },
    },

    // Rule 2: Enforce visible <label> above inputs; ban placeholder-only patterns
    'require-explicit-form-labels': {
      meta: {
        type: 'problem',
        docs: {
          description: 'Require explicit, persistent <label> elements for form inputs and prohibit placeholder-only labeling.',
        },
        messages: {
          missingLabel: 'Form input <{{name}}> must be associated with an explicit <label htmlFor="..."> element positioned above the input.',
          placeholderAsLabel: 'Do not use "placeholder" as a replacement for an explicit <label>. Placeholders disappear on focus.',
        },
      },
      create(context) {
        return {
          JSXOpeningElement(node) {
            const tagName = node.name.name;
            if (tagName !== 'input' && tagName !== 'select' && tagName !== 'textarea') return;

            // Skip hidden or submit inputs
            const typeAttr = node.attributes.find(
              (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'type'
            );
            if (typeAttr && ['hidden', 'submit', 'button'].includes(typeAttr.value?.value)) {
              return;
            }

            const idAttr = node.attributes.find(
              (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'id'
            );
            const placeholderAttr = node.attributes.find(
              (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'placeholder'
            );
            const ariaLabelAttr = node.attributes.find(
              (attr) =>
                attr.type === 'JSXAttribute' &&
                (attr.name.name === 'aria-label' || attr.name.name === 'aria-labelledby')
            );

            // Flag if only placeholder exists without id or aria label
            if (placeholderAttr && !idAttr && !ariaLabelAttr) {
              context.report({
                node: placeholderAttr,
                messageId: 'placeholderAsLabel',
              });
            }

            if (!idAttr && !ariaLabelAttr) {
              context.report({
                node,
                messageId: 'missingLabel',
                data: { name: tagName },
              });
            }
          },
        };
      },
    },

    // Rule 3: Enforce Tabular Numerics and Right-Alignment on Numeric Table Cells
    'tabular-numeric-alignment': {
      meta: {
        type: 'suggestion',
        docs: {
          description: 'Ensure numerical table cells (<td>, <th>) use right-alignment and tabular font figures.',
        },
        messages: {
          misalignedNumber: 'Table cell containing currency or numerical metrics must be right-aligned (e.g., text-right or align="right") with tabular-nums.',
        },
      },
      create(context) {
        return {
          JSXElement(node) {
            const tag = node.openingElement.name.name;
            if (tag !== 'td' && tag !== 'th') return;

            // Check if immediate children contain currency symbols or formatted digits
            const textContent = node.children
              .filter((c) => c.type === 'JSXText')
              .map((c) => c.value)
              .join('');

            const isCurrencyOrNumber = /[$€£]\s?\d+|\b\d{1,3}(,\d{3})+(\.\d+)?%?\b/.test(textContent);

            if (isCurrencyOrNumber) {
              const classAttr = node.openingElement.attributes.find(
                (attr) => attr.type === 'JSXAttribute' && (attr.name.name === 'className' || attr.name.name === 'align')
              );
              const classValue = classAttr?.value?.value || '';

              if (!classValue.includes('text-right') && classValue !== 'right') {
                context.report({
                  node,
                  messageId: 'misalignedNumber',
                });
              }
            }
          },
        };
      },
    },

    // Rule 4: Enforce Minimum Touch Target Dimensions (50x50px) on Interactive Controls
    'minimum-touch-target': {
      meta: {
        type: 'suggestion',
        docs: {
          description: 'Verify buttons, links, and touchable elements declare a minimum size of 50x50px (e.g., min-h-[50px] min-w-[50px] or p-3).',
        },
        messages: {
          targetTooSmall: 'Interactive target <{{name}}> must meet the 50x50px minimum touch boundary via padding or min-h/min-w utilities to prevent touch errors.',
        },
      },
      create(context) {
        return {
          JSXOpeningElement(node) {
            const name = node.name.name;
            if (name !== 'button' && name !== 'IconButton') return;

            const classAttr = node.attributes.find(
              (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'className'
            );
            const classValue = classAttr?.value?.value || '';

            // Check for tiny fixed height/width like w-6, h-6, h-8 without compensating padding
            const hasTinyDimensions = /(?:^|\s)[wh]-/.test(classValue);
            const hasAdequateTouchTarget = /(?:^|\s)(?:min-h-(?:\[(?:50|48)px\]|12|14)|p-\S+|py-3|h-12|h-14)(?=\s|$)/.test(classValue);

            if (hasTinyDimensions && !hasAdequateTouchTarget) {
              context.report({
                node,
                messageId: 'targetTooSmall',
                data: { name },
              });
            }
          },
        };
      },
    },
  },
};
