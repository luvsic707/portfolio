---
title: Speakmo — Store Listing & Promo
year: '2026'
categories: ['Graphic', 'Brand', 'Animation']
featured: true
order: 2
status: RELEASED
summary: Seven store screens for a voice app, live on the App Store and Google Play — one system, re-cut for both specs, and a 29-second promo built out of the same frame.

meta:
  date: 2026.10 – 2026.11
  dimension: iPhone 6.9" 1320 × 2868 · Play 1080 × 1920 · Promo 1080 × 1920
  media: Store listing design, short-form video, Illustrator
  client: Speakmo, Inc · San Francisco
  role: Digital Marketing Intern
  outcome: Live on the App Store and Google Play

# 这两条是这一页最硬的东西：图不是提案，是正在卖这个 app 的那一套。
# 地址都实际请求过 —— App Store 走 iTunes lookup API（id 6756941299，
# 开发者 Speakmo, Inc），Play 的包名 io.speakmo.app 取自商店搜索页。
releasedOn:
  - label: App Store
    href: https://apps.apple.com/us/app/speakmo/id6756941299
  - label: Google Play
    href: https://play.google.com/store/apps/details?id=io.speakmo.app

# 素材整套长在紫黑渐变上。摊在暖白纸上，十四张每张都留一圈边，
# 整页变成一叠卡片；暗底上它们连成一片，才读得出这是一套。
# C 节那两张商店页是白的 —— 白图在暗底上会变成亮方块，
# 所以单独给它们一条纸带，这正是 .paper 的用处。
ground: dark
surface: merge

# 首图原先直接用 Play 的 feature banner —— 它是 1024×500 的小横幅，
# 而首图栏是满屏 100vh 的 cover，等于把它放大三倍再裁掉两边，糊且构图不对。
# 现在这张是用 1320×2868 的原始导出拼的 3200×2000：三屏并排，缩小不放大，
# 主视觉那张摆正中 —— 手机上 cover 只剩中间一条，正好完整露出它。
# banner 本身没丢，挪到 D 节按原尺寸展示。
gallery:
  - image: ./hero-01.png
    alt: Speakmo — three App Store screens from the shipped set

cover: ./card.jpg
coverAlt: Speakmo store screen — "Audio and video micropodcasts"
draft: false
---

## A — SEVEN SCREENS

A fixed frame: eyebrow, one headline with a single word in the yellow block, device
below. The app's own dark UI does the rest of the work, so the purple never competes
with the screen it is holding.

<!-- auto:skip -->
<div class="lane">

![App Store screen 01 — Audio and video micropodcasts](./a-ios-01.png)

![App Store screen 02 — Your micropodcast, your way](./a-ios-02.png)

![App Store screen 03](./a-ios-03.png)

![App Store screen 04 — Engage with your voice](./a-ios-04.png)

![App Store screen 05 — Every word lights up](./a-ios-05.png)

![App Store screen 06 — Style it in seconds](./a-ios-06.png)

![App Store screen 07 — Shareable videos, post anywhere](./a-ios-07.png)

</div>

## B — THE SAME SYSTEM AT THE OTHER SPEC

Play wants 1080 × 1920 — shorter than Apple's 6.9". Not a rescale: the headline
re-breaks and the device moves up, so the yellow block keeps its weight against a
frame that lost a fifth of its height.

<!-- auto:skip -->
<div class="lane">

![Play screen 01](./b-play-01.png)

![Play screen 02](./b-play-02.png)

![Play screen 03](./b-play-03.png)

![Play screen 04](./b-play-04.png)

![Play screen 05](./b-play-05.png)

![Play screen 06](./b-play-06.png)

![Play screen 07](./b-play-07.png)

</div>

## C — AS SHIPPED

<!-- 两张商店页都是白底，不能上暗底 —— 给它们一条通栏纸带。 -->
<!-- auto:skip -->
<div class="paper">

<div class="solo">

![The App Store listing, live](./c-store-ios.png)

</div>

<div class="solo">

![The Google Play listing, live](./c-store-play.png)

</div>

</div>

## D — THE PROMO

<!-- 竖片不要按版心等分：9:16 在 620 宽就是 1102 高，比一屏还高，
     整节会变成一块立板。.aside 把它锁在 240–340 宽，字排到右边。 -->
<!-- auto:skip -->
<div class="aside">

<p><video src="/media/speakmo/promo.mp4" poster="/media/speakmo/promo-poster.jpg" width="1080" height="1920" muted loop playsinline preload="none" data-autoplay aria-label="Speakmo — twenty-nine-second promo film"></video></p>

<div class="say">

Twenty-nine seconds, vertical, same frame as the store set.

It opens on a question rather than the product, runs three feature beats — voice
note, style it, post it — and lands on the App Store badge.

The captions light up a word at a time, because most of it is watched with the
sound off.

</div>

</div>

## E — THE FEATURE BANNER

Play's one landscape slot, 1024 × 500. The same headline and yellow block, but there is
no device to hold — so the content tiles carry the frame instead.

<!-- 1024×500 的东西就按 1024×500 看，别拉大。 -->
<!-- auto:skip -->
<div class="solo">

![Speakmo — Google Play feature graphic](./d-feature.png)

</div>
