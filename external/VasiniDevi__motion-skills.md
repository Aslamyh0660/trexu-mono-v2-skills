# External skill bundle · VasiniDevi/motion-skills

| | |
|---|---|
| Source | https://github.com/VasiniDevi/motion-skills (branch `main`) |
| Licence | MIT (declared in README; no LICENSE file in repo) |
| Copyright | Copyright VasiniDevi (MIT per README) |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (Python scene/timeline engine, keyframe engine, templates) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

> **Note:** The repo has no LICENSE file; its README states 'License: MIT'. Vendored on that declaration — re-check before any public redistribution.

## Contents

- `motion_engine` — https://github.com/VasiniDevi/motion-skills/tree/main/motion_engine
- `lottie_engine` — https://github.com/VasiniDevi/motion-skills/tree/main/lottie_engine
- `motion_templates` — https://github.com/VasiniDevi/motion-skills/tree/main/motion_templates
- `README.md` — https://github.com/VasiniDevi/motion-skills/blob/main/README.md


---

## FILE `README.md`
Source: https://github.com/VasiniDevi/motion-skills/blob/main/README.md

### Motion Skills

Programmatic motion design skills for AI coding agents. Create motion infographics, kinetic typography, and animated data visualizations entirely in Python with automatic MP4 export.

#### Skills

##### `motion_engine` — Core Rendering Framework
Scene-based timeline composition with elements (Text, Rect, Circle, Gradient, Image), 31+ easing functions, particle systems, shape morphing. Renders PIL frames to MP4 via OpenCV.

##### `lottie_engine` — Keyframe Animation
JSON-serializable keyframe timelines with layer-based property animation. Export to MP4 or self-contained interactive HTML. Includes 12 animation presets.

##### `motion_templates` — Ready-Made Templates
High-level templates: slide decks (5 slide types, 4 themes), kinetic typography, animated data viz (bar charts, counters, pie charts), lower thirds, transitions.

#### Installation

```bash
npx skills add VasiniDevi/motion-skills -a replit
npx skills add VasiniDevi/motion-skills -a claude-code
```

#### Requirements

- Python 3.10+
- PIL/Pillow
- numpy
- opencv-python

```bash
pip install Pillow numpy opencv-python
```

#### Quick Start

```python
import sys, os
sys.path.insert(0, os.path.expanduser("~/.claude/skills"))

from motion_templates.slides import SlideDeck, TitleSlide, StepSlide, SummarySlide

deck = SlideDeck(theme="dark_purple")
deck.add(TitleSlide("Hello World", subtitle="Motion Skills Demo"))
deck.add(StepSlide(number="01", title="Create", desc="Build animations in Python"))
deck.add(SummarySlide(items=["No browser needed", "Pure Python", "MP4 export"]))
deck.render("output.mp4")
```

#### License

MIT

---

## SKILL `motion_engine`
Source: https://github.com/VasiniDevi/motion-skills/blob/main/motion_engine/SKILL.md

---
name: motion-engine
description: Use when creating programmatic motion graphics, animations, or video content in Python. Provides Scene-based timeline composition with elements, easing, particles, and shape morphing — renders directly to MP4.
---

### Motion Engine — Programmatic Motion Design

Core rendering framework for creating animations in pure Python. No browser, no Node.js — just PIL + numpy + OpenCV.

#### Installation

Already installed. Modules live at `~/.claude/skills/motion_engine/`.

Add to Python path before importing:
```python
import sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills"))
```

#### Quick Start

```python
import sys, os
sys.path.insert(0, os.path.expanduser("~/.claude/skills"))

from motion_engine.scene import Scene
from motion_engine.elements import Text, Rect, Circle, GradientRect, ImageElement
from motion_engine.easing import get_easing
from motion_engine.color import parse_color, lerp_color
from motion_engine.particles import ParticleSystem
from motion_engine.morph import interpolate_shapes, circle_points, star_points

### Create scene (vertical video: 1080x1920)
scene = Scene(1080, 1920, fps=30, bg="#0a0a12")

### Add elements with timeline
title = Text("Hello World", font_size=96, color="#7c6aff", pos=(540, 960))
scene.add(title, enter=0.0, dur=3.0, exit=4.0,
          enter_anim="fade_up", exit_anim="fade_out")

### Render to MP4
scene.render("output.mp4")
```

#### Elements

##### Text
```python
Text(text, font_size=48, color="#fff", font=None, bold=False,
     align="center", max_width=None, line_height=1.3,
     pos=(x, y), anchor=(0.5, 0.5), opacity=1.0, scale=1.0, rotation=0.0)
```

##### Rect
```python
Rect(width, height, color="#fff", border_radius=0,
     border_color=None, border_width=0,
     gradient_end=None, gradient_angle=0,
     pos=(x, y), ...)
```

##### GradientRect
```python
GradientRect(width, height, start_color="#7c6aff", end_color="#ff6ab0",
             angle=45, border_radius=20, pos=(x, y))
```

##### Circle
```python
Circle(radius, color="#fff", border_color=None, border_width=0, pos=(x, y))
```

##### Line
```python
Line(start=(x1, y1), end=(x2, y2), color="#fff", width=2)
```

##### ImageElement
```python
ImageElement(source="path.png", width=200, height=None, pos=(x, y))
```

#### Scene.add() Parameters

```python
scene.add(element,
    enter=0.0,          # when element appears (seconds)
    dur=3.0,            # visible duration
    exit=None,          # when exit starts (default: enter + dur)
    enter_anim="fade_in",  # enter animation name
    exit_anim="fade_out",  # exit animation name
    enter_dur=0.4,      # enter animation duration
    exit_dur=0.4,       # exit animation duration
    enter_easing="ease_out_cubic",
    exit_easing="ease_in_cubic",
    z_index=0,          # layer ordering
)
```

##### Enter Animations
`fade_in`, `fade_up`, `fade_down`, `fade_left`, `fade_right`, `scale_in`, `scale_up`, `bounce_in`, `slide_up`, `slide_down`, `slide_left`, `slide_right`, `none`

##### Exit Animations
`fade_out`, `scale_out`, `slide_up`, `slide_down`, `fade_up`, `fade_down`, `none`

#### Easing Functions

All standard easings: `linear`, `ease_in/out/in_out_` + `sine`, `quad`, `cubic`, `quart`, `quint`, `expo`, `circ`, `back`, `elastic`, `bounce`.

Custom: `cubic_bezier(x1, y1, x2, y2)` returns an easing function.

#### Particles

```python
ps = ParticleSystem(
    max_particles=500, emit_rate=50,
    lifetime=2.0, speed=100, gravity=50,
    size_start=4, size_end=0,
    color_start="#7c6aff", color_end="#ff6ab0",
    fade_out=True
)
ps.emit_pos = (540, 960)

def on_frame(canvas, t, frame_num):
    ps.update(1/30)
    return ps.draw(canvas)

scene.on_frame(on_frame)
```

#### Shape Morphing

```python
from motion_engine.morph import circle_points, star_points, interpolate_shapes, draw_shape

shape_a = circle_points(540, 960, 100)
shape_b = star_points(540, 960, 120, 50, tips=5)

### In a frame callback:
points = interpolate_shapes(shape_a, shape_b, t=0.5)
draw_shape(canvas, points, fill=(124, 106, 255, 200))
```

#### Per-Frame Callbacks

```python
def custom_effect(canvas, t, frame_num):
    # t = time in seconds, frame_num = frame index
    # Modify canvas (PIL RGBA Image) and return it
    return canvas

scene.on_frame(custom_effect)
```

#### Color Utilities

```python
from motion_engine.color import parse_color, lerp_color, gradient_colors, Color

c = parse_color("#7c6aff")    # Color object
c = parse_color((255, 0, 0))  # RGB tuple
c.rgba  # (124, 106, 255, 255)
c.hex   # "#7c6aff"

mid = lerp_color("#ff0000", "#0000ff", 0.5)  # purple
colors = gradient_colors("#000", "#fff", 10)  # 10-step gradient
```

---

## SKILL `lottie_engine`
Source: https://github.com/VasiniDevi/motion-skills/blob/main/lottie_engine/SKILL.md

---
name: lottie_engine
description: Use when creating keyframe-based animations with JSON-serializable timelines. Provides layer-based keyframe animation with easing, presets, and export to both MP4 and interactive HTML.
---

### Lottie Engine — Keyframe Animation System

JSON-serializable keyframe animation system. Define animations as layers with keyframed properties, export to MP4 or interactive HTML.

#### Quick Start

```python
import sys, os
sys.path.insert(0, os.path.expanduser("~/.claude/skills"))

from motion_engine.elements import Text, Rect
from lottie_engine.schema import Animation
from lottie_engine.presets import fade_in, slide_up, bounce_in, stagger_in

### Create animation
anim = Animation(width=1080, height=1920, duration=5.0, fps=30, bg="#0a0a12")

### Add layer with element
title = Text("Claude Code", font_size=96, color="#7c6aff", pos=(540, 400))
layer = anim.add_layer("title", element=title)

### Keyframe properties directly
layer.keyframe(0.0, opacity=0, y=1000)
layer.keyframe(0.5, opacity=1, y=400, easing="ease_out_back")
layer.keyframe(4.5, opacity=1, y=400)
layer.keyframe(5.0, opacity=0, y=380)

### Export
anim.export_mp4("output.mp4")
anim.export_html("output.html")
```

#### Layer Keyframing

```python
layer = anim.add_layer("name", element=some_element, z_index=0)

### Set keyframes: time, easing, then any property=value pairs
layer.keyframe(time, easing="ease_out_cubic",
    opacity=1.0,    # 0-1
    x=540.0,        # horizontal position
    y=960.0,        # vertical position
    scale=1.0,      # uniform scale
    rotation=0.0,   # degrees
)
```

#### Animation Presets

```python
from lottie_engine.presets import (
    fade_in, fade_out, slide_up, slide_down, slide_left, slide_right,
    bounce_in, bounce_out, pop_in, scale_pulse, rotate_in, stagger_in
)

### Apply to a layer
fade_in(layer, start=0.0, dur=0.5)
slide_up(layer, start=0.0, dur=0.5, from_y=200, to_y=0)
bounce_in(layer, start=0.0, dur=0.6)
pop_in(layer, start=0.0, dur=0.5)  # elastic

### Stagger multiple layers
stagger_in([layer1, layer2, layer3], start=0.5, stagger=0.15, preset="slide_up")
```

#### JSON Serialization

```python
### Save/load animation definitions
anim.save_json("animation.json")
loaded = Animation.load_json("animation.json")

### Or work with dicts
data = anim.to_dict()
anim2 = Animation.from_dict(data)
```

#### HTML Export

Generates a self-contained HTML file with:
- CSS-driven animation playback via requestAnimationFrame
- Play/Pause/Restart controls
- Timeline scrubber
- All easing functions implemented in JS
- No external dependencies

#### MP4 Export

Uses the motion_engine renderer (PIL + OpenCV). Each frame:
1. Creates RGBA canvas at animation resolution
2. Interpolates all layer properties at current time
3. Renders elements with transform and opacity
4. Encodes frame to H.264 MP4

---

## SKILL `motion_templates`
Source: https://github.com/VasiniDevi/motion-skills/blob/main/motion_templates/SKILL.md

---
name: motion_templates
description: Use when building presentation videos, kinetic typography, animated data visualizations, lower thirds, or slide decks. Provides ready-made templates that compose motion_engine and lottie_engine into polished motion graphics.
---

### Motion Templates — Ready-Made Animation Templates

High-level templates for common motion design patterns. Built on top of `motion_engine` and `lottie_engine`.

#### Quick Start — Slide Deck

```python
import sys, os
sys.path.insert(0, os.path.expanduser("~/.claude/skills"))

from motion_templates.slides import SlideDeck, TitleSlide, StepSlide, BulletSlide, SummarySlide

deck = SlideDeck(theme="dark_purple")
deck.add(TitleSlide("Mastering Claude Code", subtitle="Pro Workflow Tips"))
deck.add(StepSlide(number="01", title="Technical Interview", desc="Make Claude ask questions first"))
deck.add(BulletSlide("Key Concepts", items=["Context management", "Modular assembly", "Quality gates"]))
deck.add(SummarySlide(items=["Interview first", "Build in modules", "Control context"]))
deck.render("presentation.mp4")
```

#### Slide Types

##### TitleSlide
```python
TitleSlide(title, subtitle="", duration=5.0, title_size=80, subtitle_size=36)
```

##### StepSlide
```python
StepSlide(number="01", title="Step Name", desc="Details", duration=6.0)
```

##### BulletSlide
```python
BulletSlide(title, items=["Item 1", "Item 2"], duration=7.0, bullet_char="•")
```

##### SummarySlide
```python
SummarySlide(items=["Point 1", "Point 2"], title="Summary", duration=7.0)
```

##### ImageSlide
```python
ImageSlide(image_path="photo.png", caption="Description", duration=5.0)
```

#### Themes

`dark_purple` (default), `dark_blue`, `dark_green`, `light`

Each theme defines: `bg`, `accent`, `accent2`, `text`, `text_secondary`, `card_bg`, `card_border`.

#### Kinetic Typography

```python
from motion_templates.kinetic import word_by_word, scale_burst, typewriter, text_stack

scene = Scene(1080, 1920, fps=30, bg="#0a0a12")

### Word-by-word reveal
end = word_by_word(scene, "Hello World Welcome", pos=(540, 960), start=0.0)

### Scale burst (dramatic emphasis)
end = scale_burst(scene, "WOW!", pos=(540, 960), start=end, font_size=120)

### Typewriter effect
end = typewriter(scene, "Loading systems...", pos=(540, 960), start=end)

### Stacked lines with staggered entrance
end = text_stack(scene, ["Line 1", "Line 2", "Line 3"], center=(540, 960), start=end)

scene.render("kinetic.mp4")
```

#### Data Visualization

```python
from motion_templates.data_viz import animated_bar_chart, animated_counter, animated_pie_chart

scene = Scene(1080, 1920, fps=30, bg="#0a0a12")

### Animated bar chart
end = animated_bar_chart(scene,
    data=[("Python", 85), ("JavaScript", 72), ("Rust", 45)],
    pos=(540, 500), start=0.0, build_dur=2.0, hold=3.0)

### Counting number
end = animated_counter(scene, target=10000, pos=(540, 1000),
    start=end, prefix="$", suffix="+", font_size=96)

### Pie chart
end = animated_pie_chart(scene,
    data=[("A", 40, "#7c6aff"), ("B", 30, "#ff6ab0"), ("C", 30, "#4ade80")],
    pos=(540, 1400), start=end, donut=True)

scene.render("data_viz.mp4")
```

#### Lower Thirds & Title Cards

```python
from motion_templates.lower_thirds import lower_third, title_card, name_plate

scene = Scene(1080, 1920, fps=30, bg="#0a0a12")

### Lower third (name + role)
end = lower_third(scene, name="John Doe", title="Senior Engineer", start=0.0)

### Full-screen title card
end = title_card(scene, title="Chapter 1", subtitle="Getting Started", start=end)

### Gradient name plate
end = name_plate(scene, name="Jane Smith", role="CEO", start=end)

scene.render("lower_thirds.mp4")
```

#### Transitions

```python
from motion_templates.transitions import wipe_transition, dissolve_transition, zoom_transition

### Between slide content:
wipe_transition(scene, start=5.0, dur=0.6, direction="left")
dissolve_transition(scene, start=5.0, dur=0.8)
zoom_transition(scene, start=5.0, dur=0.6)
```

#### Custom Themes

```python
deck = SlideDeck(theme="dark_purple")
### Override individual colors:
deck.theme["accent"] = "#ff6b6b"
deck.theme["bg"] = "#1a0a0a"
```
