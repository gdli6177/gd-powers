# WeChat Formatting Compatibility

## Copy rendered content

The WeChat Official Account editor is a rich-text editor. Opening an `.html` file is not the same as importing its source. Open the generated file in a browser, select the rendered article region, copy it, and paste that rich content into WeChat.

Pasting literal tags such as `<h2>标题</h2>` normally produces text rather than the intended layout unless a separate source-editing extension is installed.

## Why styles are inline

WeChat sanitizes pasted markup and may discard document-level CSS. The converter puts presentation rules directly on article elements to maximize preservation. It excludes JavaScript, event handlers, external stylesheets, and web fonts because they are unsafe or unreliable in the editor.

## Images

Treat every image warning as actionable:

- **Local paths** such as `./cover.png` work only on the machine that opens the preview. Upload the image manually in WeChat.
- **External HTTPS images** may display in the browser but can be filtered, hotlink-blocked, or copied without durable media. Replace them through WeChat's image uploader.
- **Data URLs** are omitted because the editor does not reliably preserve them.

After pasting, verify every image in WeChat's own preview. This skill does not upload media or rewrite image URLs through the WeChat API.

## Elements that need attention

- Keep heading levels shallow and check their spacing after paste.
- Check list indentation, especially nested-looking source content.
- Expect code blocks to be readable but not syntax-highlighted.
- Keep tables small enough for a phone screen; wide tables may scroll in the local preview but not behave identically in WeChat.
- Open links from the WeChat preview to confirm they survived sanitization.
- Avoid interactive SVG, forms, iframes, video embeds, and complex positioned layouts.

## Pre-publish checklist

1. Paste only the “文章正文” region.
2. Confirm title hierarchy and paragraph spacing.
3. Replace or re-upload every uncertain image.
4. Check links, lists, quotes, tables, and code blocks.
5. Use WeChat's mobile preview on a real phone.
6. Save a draft before publishing.

## API publishing is separate

The WeChat draft API accepts constrained HTML in its content field, but it requires account credentials, access tokens, IP allowlisting, cover media, and WeChat-hosted article images. Automatic draft upload and publishing are intentionally outside this skill's scope.
