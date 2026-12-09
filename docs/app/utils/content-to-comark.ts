import { decompressTree } from '@nuxt/content/runtime'
import type { MarkdownRoot } from '@nuxt/content'
import type { MarkdownDocumentProps, Node } from '@comark/vue'

type ContentNode = ReturnType<typeof decompressTree>['children'][number]

function nodeText(node: ContentNode): string {
  if (node.type === 'text') return node.value
  if (node.type === 'element') return node.children.map(nodeText).join('')
  return ''
}

function toComarkNode(node: ContentNode): Node {
  if (node.type === 'text') return node.value
  if (node.type === 'comment') return [null, {}, node.value]

  const { className, ...props } = node.props || {}
  if (className) {
    props.class = [props.class, ...(Array.isArray(className) ? className : [className])].filter(Boolean).join(' ')
  }
  if (node.tag === 'pre' && typeof props.code !== 'string') {
    props.code = node.children.map(nodeText).join('')
  }

  return [node.tag, props, ...node.children.map(toComarkNode)]
}

export function contentToComark(body: MarkdownRoot): NonNullable<MarkdownDocumentProps['value']> {
  return {
    nodes: decompressTree(body).children.map(toComarkNode),
    frontmatter: {},
    meta: {}
  }
}
