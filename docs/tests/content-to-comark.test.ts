import assert from 'node:assert/strict'
import { test } from 'node:test'
import { compressTree } from '@nuxt/content/runtime'
import { contentToComark } from '../app/utils/content-to-comark.ts'

test('preserves prose, named slots, classes, and highlighted code', () => {
  const body = compressTree({
    type: 'root',
    children: [
      { type: 'element', tag: 'h2', props: { id: 'titulo', className: ['heading', 'strong'] }, children: [{ type: 'text', value: 'Título' }] },
      { type: 'element', tag: 'card', props: { title: 'Dashboard' }, children: [
        { type: 'element', tag: 'template', props: { 'v-slot:header': '' }, children: [{ type: 'text', value: 'Cabecera' }] }
      ] },
      { type: 'element', tag: 'pre', props: { language: 'ts', code: 'const x = 1\n' }, children: [
        { type: 'element', tag: 'code', props: {}, children: [
          { type: 'element', tag: 'span', props: { className: ['line'] }, children: [{ type: 'text', value: 'const x = 1' }] }
        ] }
      ] }
    ]
  })

  assert.deepEqual(contentToComark(body).nodes, [
    ['h2', { id: 'titulo', class: 'heading strong' }, 'Título'],
    ['card', { title: 'Dashboard' }, ['template', { 'v-slot:header': '' }, 'Cabecera']],
    ['pre', { language: 'ts', code: 'const x = 1\n' }, ['code', {}, ['span', { class: 'line' }, 'const x = 1']]]
  ])
})

test('derives Mermaid source from Studio preview trees and reflects updates', () => {
  const draft = (code: string) => compressTree({
    type: 'root',
    children: [
      { type: 'element', tag: 'pre', props: { language: 'mermaid' }, children: [
        { type: 'element', tag: 'code', props: {}, children: [{ type: 'text', value: code }] }
      ] }
    ]
  })

  assert.deepEqual(contentToComark(draft('A-->B')).nodes, [
    ['pre', { language: 'mermaid', code: 'A-->B' }, ['code', {}, 'A-->B']]
  ])
  assert.deepEqual(contentToComark(draft('B-->C')).nodes, [
    ['pre', { language: 'mermaid', code: 'B-->C' }, ['code', {}, 'B-->C']]
  ])
})
