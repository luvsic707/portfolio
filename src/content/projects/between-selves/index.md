---
title: Between Selves — Flowing Through Identities
year: '2026'
categories: ['Illustration', 'Graphic']
featured: false
order: 6
status: SHOWN
summary: A five-hour interactive exhibition on fluid identity in Melbourne — work on the walls, a passport people filled in themselves, and thirty-five henna designs drawn onto whoever sat down.

meta:
  date: 2026.05.22
  dimension: Balam Balam Place, Brunswick, Melbourne
  media: Exhibition, Henna, Interactive
  supported: The University of Melbourne

surface: merge
underlay: ./a-wall-run.jpg

gallery:
  # 走场视频放开屏。
  #
  # 它是竖幅 1080x1440、13.4 秒的混剪 —— 量过，56% 是横素材上下各垫
  # 360px 黑边烤在竖画布里，44% 是真竖幅铺满，13 秒里来回切 8 次。
  # 所以不能裁：按 3:2 裁掉黑边，那 44% 竖幅片段的人头就被切掉了。
  #
  # 不裁反而对 —— HeroGallery 的视频格本来就是 #08080a 近黑底配
  # object-fit: contain，烤死的黑边和黑底融成一片，那些黑边于是不再是
  # 瑕疵，而是画框。整屏高度（.stage 是 100svh）也已经是现成的。
  #
  # poster 取第 7.5 秒 —— 那是真竖幅的一段，展墙、长桌、十来个人在动手
  # 同时在画面里。没有 poster 的话首屏会先黑一下。
  #
  # 轮播不会把视频切断：有视频的那一格不排定时器，等 ended 再翻页。
  - video: /media/between-selves/a-walkthrough.mp4
    silent: true
    poster: ./a-walkthrough-poster.jpg
    alt: Walking the room — five hours, a hundred and fifty people
  - image: ./hero-01.jpg
    alt: Henna, finished

cover: ./card.jpg
draft: false
---

## A — THE SHOW

Thirteen to eighteen hundred, one room, free entry. Painting, photography and
film on the walls; a long table in the middle where none of it stayed on the wall.

<!-- auto:skip -->

<div class="full">

![The long wall](./a-wall-run.jpg)

</div>

<div class="pair">

![Colour works, from the door](./a-wall-colour.jpg)

![The room before opening](./a-room.jpg)

</div>

<div class="pair">

![Print grid](./a-grid-prints.jpg)

![The far wall](./a-wall-long.jpg)

</div>

<div class="full">

![Between Selves — the poster](./a-poster.jpg)

</div>


## B — IDENTITY PASSPORT

Everyone got a blank passport at the door and spent the afternoon stamping it —
a page per station, filled in by hand. By five it was the thing people were
carrying around, not the thing they came to look at.

<!-- auto:skip -->

<div class="pair">

![The table, full](./b-table-wide.jpg)

![Stamping a page](./b-table-close.jpg)

</div>

<div class="pair">

![Cards and stamps](./b-cards.jpg)

![Workshop materials](./b-materials.jpg)

</div>


## C — HENNA

Thirty-five designs over five hours, drawn freehand onto whoever sat down.
Nothing was pre-planned — each one was worked out on the hand it was going on.

<!-- auto:skip -->

<div class="full">

![Finished](./c-henna-hand.jpg)

</div>

<div class="pair">

![Drawing](./c-henna-making.jpg)

![Two hands](./c-henna-hands.jpg)

</div>

<div class="full">

![On the arm](./c-henna-arm.jpg)

</div>


## D — FIVE HOURS

A hundred and fifty people through the room. The installation ended up the most
photographed thing at the festival, which was the point — the work was supposed
to leave with them.

<!-- auto:skip

     走场视频挪去开屏了，这里不再重复 —— 同一段片子在一页上出两次
     没有意义。剩下这四张照片本来就把这一节讲完了：
     一个观众、一个在试戴、一屋子人、一场放映。 -->

<div class="pair">

![Visitor](./d-visitor.jpg)

![Trying things on](./d-glasses.jpg)

</div>

<div class="pair">

![In the room](./d-group.jpg)

![Screening](./d-screening.jpg)

</div>
