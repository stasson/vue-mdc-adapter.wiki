## Components
* [Button](components#button)  
* [Cards](components#cards)  
* [Checkbox](components#checkbox)  
* [Dialog](components#dialog)  
* [Drawer](components#drawer)  
* [FAB](components#fab)  
* [Grid List](components#grid-list)  
* [Icon Toggle](components#icon-toggle)  
* [Layout Grid](components#layout-grid)  
* [List](components#list)  
* [Menu](components#menu)  
* [Radio](components#radio)  
* [Select](components#select)  
* [Snackbar](components#snackbar)  
* [Switch](components#switch)  
* [Tabs](components#tabs)  
* [Textfield](components#textfield)  
* [Toolbar](components#toolbar)  
* [Typography](components#typography)  

## Button

```html
  <mdc-button @click="onClick" :disabled="buttonDisabled">click me</mdc-button>
```

```javascript
var vm = new Vue({
  data:{
    buttonDisabled: false
  },
  methods: {
    onClick () {...} 
  }
})
```

### events

| event | args | Description |
|-------|------|-------------|
|`@click`||emited on click |


### props

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`:disabled`|String|| disable the button |
|`primary`|Boolean|| primary color |
|`accent`|Boolean|| accent color |
|`compact`| Boolean|| compact design |
|`dense`| String|| dense design |
|`raised`| Boolean|| raised design |


Add `primary` `accent` `dense` `compact` or `raised` attributes to change the 
design:

```html
<mdc-button dense>Dense Button</mdc-button>
<mdc-button raised primary>Primary Raised Button </mdc-button>
<mdc-button raised compact accent>Accent Compact Raised Button</mdc-button>
```

> note: those are initializer attributes, not dynamic properties

### button link

```html
<a href="#"><mdc-button dense>Link</mdc-button></a>
```

### Reference
- https://material-components-web.appspot.com/button.html
- https://material.io/guidelines/components/buttons.html

# Cards

The card package provides the building blocks to compose your card components

```html
<mdc-card>
  <mdc-card-header :title="title" :subtitle="subtitle" />
  <mdc-card-text> {{ text }} </mdc-card-text> 
  <mdc-card-actions :actions="actions" @action="onAction" />
</mdc-card>
```

```javascript
var vm = new Vue({
  data: {
    title: 'Title',
    subtitle: 'Subtitle',
    text: 'Lorem ipsum dolor sit amet, ...',
    actions: ['action1', 'action2'],
  },
  methods: {
    onAction: function (action) {
      console.log('card action triggered: '+ action)
    } 
  }
})
```

## Content blocks

Cards are composed of different content blocks, which are typically laid out in 
vertical succession.

### Rich Media

```html
<mdc-card>
  <mdc-card-media :src="media.jpg" :height="90" />
</mdc-card>
```

`mdc-card-media` is used for showing rich media in cards, and optionally as a 
container:

```html
<mdc-card>
  <mdc-card-media :src="media.img" :height="150" dark>
    <mdc-card-title>Title</mdc-card-title>
  </mdc-card-media>
</mdc-card>
```

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`src`| String|required| the backgound image source |
|`height`|number|| height of the rich media in px |
|`dark`|String|| wether the image is dark, applies dark-theme |


### Primary  (Title/Subtitle)

```html
<mdc-card>
  <mdc-card-header :title="title" :subtitle="subtitle" />
</mdc-card>
```

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`title`      | String  || the title |
|`subtitle`   | String  || the subtitle |
|`large-title`| Boolean || wether the title should be large |

### Supporting Text

```html
<mdc-card>
  <mdc-card-text> {{ text }} </mdc-card-text> 
</mdc-card>
```

### Actions

```html
<mdc-card>
  <mdc-card-actions :actions="actions" @action="onAction" />
</mdc-card>
```

This area is used for showing different actions the user can take. The `actions`
property is an array of { action, text } object litteral. The `action` member is 
passed as parameter to the `action` event. The `text` member is action button 
text:

```html
<mdc-card>
  <mdc-card-actions 
  :actions="[{action: 'action1', text: 'Do something'}, ...]"  />
</mdc-card>
```

The actions array items can also be Strings for shorthand:    

```html
<mdc-card>
  <mdc-card-actions :actions="['action1', 'action2']"  />
</mdc-card>
```

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`:actions`| String|| array of action Objects or action Strings |
|`@action`| number|| binds action event |

### Horizontal block

You can stack multiple card blocks horizontally instead of vertically, by 
placing them inside of a `mdc-card-horizontal` block:

```html
<mdc-card>
  <mdc-card-horizontal>
    <mdc-card-header :title="title" :subtitle="subtitle" />
    <mdc-card-actions vertical :actions="['action1', 'action2']" />
  </mdc-card-horizontal> 
</mdc-card>
```

### Media image

`mdc-media-img` is designed to be used in horizontal blocks, taking up a 
fixed height, rather than stretching to the width of the card.

```html
<mdc-card>
  <mdc-card-horizontal>
    <mdc-card-header :title="title" :subtitle="subtitle" />
    <mdc-card-img src="image.jpg" mult="1.5" />
  </mdc-card-horizontal> 
</mdc-card>
```

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`src`| String|| image source |
|`mult`| Number|| optional size multiplicator, can be `1.5`, `2` or `3`" |


> Unlike media blocks, media items are not designed to be used as optional 
containers.


### Reference
- https://material.io/components/web/catalog/cards


## Checkbox

```html
<mdc-checkbox  :label="label" v-model="checked"/>
```

```javascript
var vm = new Vue({
  data: {
    label: 'This is a checkbox',
    checked: true
  }
})
```

### Indeterminate checkbox
```html
<mdc-checkbox  :label="label" v-model="checked"
    :indeterminate.sync="indeterminate" />
```

```javascript
var vm = new Vue({
  data: {
    label: 'This is a checkbox',
    checked: false,
    indeterminate: true
  }
})
```


### props

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`checked`|Boolean|| whether the checkbox is checkecked, bind with `v-model` |
|`indeterminate`|Boolean|| whether the checkbox is in indeterminate state bind with `.sync` modifier | |
|`disabled`| Boolean|| whether the checkbox is disabled |
|`label`| String|| checkbox label |
|`align-end`| Boolean|| align the checkbox after the label |
|`value`|String| `'on'`| checkbox value |


### Reference
- https://material.io/components/web/catalog/input-controls/checkboxes/
- https://material.io/guidelines/components/selection-controls.html#selection-controls-checkbox

## Dialog

```html
  <mdc-dialog ref="dialog" title="Title" accept="Accept" cancel="Decline"
    @accept="onAccept" @cancel="onDecline">
    {{ dialogText }}  
  </mdc-dialog>
```

```javascript
var vm = new Vue({
  data: {
    dialogText: 'Lorem ipsum dolor sit amet, ...',
  },
  methods: {
    showDialog () {
      this.$refs.dialog.show()
    },
    onAccept () {
      console.log('accepted')
    },
    onDecline () {
      console.log('declined')
    },
  }
})
```

### props

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`title`|String| required | the dialog title |
|`accept`|String|`'Ok'`| the dialog accept button text   |
|`cancel`| String| `'cancel'`| the dialog cancel button text  |
|`scrollable`| String|| whether the dialog is scrollable |
|`@accept`| String|| emited when dialog is accepted   |
|`@cancel`| String|| emited when dialog is cancelled   |
|`dark`| boolean| | set the dark theme |


### Reference
- https://material.io/components/web/catalog/dialogs/


## Floating Action Buttons

```html
  <mdc-fab>favorite</mdc-fab>
  <mdc-fab mini>favorite</mdc-fab>
  <mdc-fab plain>favorite</mdc-fab>
  <mdc-fab mini plain>favorite</mdc-fab>
  <mdc-fab plain fixed @click="scrollToTop">home</mdc-fab>
```

> refer to [Material Design Icon Font](https://material.io/icons/) for the list of icons 


### events

| event | args | Description |
|-------|------|-------------|
|`@click`||emited on click |


### props

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`:disabled`|String|| disable the fab |
|`mini`|Boolean|| mini style (40x40 pixels)|
|`plain`|Boolean|| plain style (white background)|
|`absolute`| Boolean|| set bottom right absolute position |
|`fixed`| Boolean|| set bottom right fixed position |


### Reference
- https://material.io/components/web/catalog/buttons/floating-action-buttons/## Grid List

Grid Lists are best suited for presenting homogeneous data, typically images.
Each item in a grid list is called a tile. Tiles maintain consistent width,
height, and padding across screen sizes.

```html
<mdc-grid-list with-support-text>
  <mdc-grid-tile ratio="16x9"  
    v-for="(item, index) in tiles" :key="index"
    :src="item.src"
    :title="item.title"
    :support-text="item.desc"
    >
  </mdc-grid-tile>
</mdc-grid-list>
```

```javascript
var vm = new Vue({
  data:{
    tiles: [
      {
        src: 'image1.jpg',
        title: 'First Image',
        desc: 'lore ipsum'
      },
      {
        src: 'image2.jpg',
        title: 'Second Image',
        desc: 'lore ipsum'
      }
    ]
  },
})
```


### props

#### mdc-grid-list

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`width`|Number|| tile's width |
|`ratio`|String| 1x1 | tiles's aspect ratio `16x9 2x3 3x2 4x3 3x4` (default is 1x1) |
|`narrow-gutter`| Boolean|| set's tiles padding to 1px (default is 4px) |
|`header-caption`| Boolean|| whether tiles have header caption (default is footer) |
|`icon-align-start`| Boolean|| whether tiles have a start icon |
|`icon-align-end`| Boolean|| whether tiles have an end icon |
|`with-support-text`| Boolean|| whether tiles have support text |

#### mdc-grid-tile

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`src`|String|| image source |
|`cover`|Boolean|| image cover  |
|`icon`|String|| icon name |
|`title`|String|| title name |
|`support-text`|String|| support text |


### Image only tiles

```html
  <mdc-grid-list>
    <mdc-grid-tile 
      v-for="(item, index) in tiles" :key="index"
      :src="item.src"
      >
    </mdc-grid-tile>
  </mdc-grid-list>
```

### Image only tiles

```html
  <mdc-grid-list>
    <mdc-grid-tile 
      v-for="(item, index) in tiles" :key="index"
      :src="item.src"
      >
    </mdc-grid-tile>
  </mdc-grid-list>
```

### tiles with icon
```html
<mdc-grid-list with-support-text icon-align-start>
  <mdc-grid-tile  
    v-for="(item, index) in tiles" :key="index"
    :src="item.src"
    :title="item.title"
    :support-text="item.desc"
    :icon="item.icon"
    >
  </mdc-grid-tile>
</mdc-grid-list>
```

### Reference
- https://material.io/components/web/catalog/grid-lists


## Icon Toggle

```html
  <mdc-icon-toggle v-model="toggle"
    toggle-on="favorite" label-on="Remove from favorites"
    toggle-off="favorite_border" label-off="Add to favorites" >
  </mdc-icon-toggle>
```

```javascript
var vm = new Vue({
  data: {
    toggle: false  
  }
})
```

> refer to [Material Design Icon Font](https://material.io/icons/) for the list of icons 


### props

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`v-model`|Boolean|| togggle state binding |
|`:disabled`|Boolean|| wether component is disabled |
|`primary`|Boolean|| set primary theme |
|`accent`|Boolean|| set accent theme |
|`toggle-on`|String|| toggled on icon name |
|`toggle-off`|String|| toggled off icon  name |
|`label-on`|String|| toggled on aria-label attribute |
|`label-off`|String||  toggled on aria-label attribute |
|`class-on`|String|| optional css class when toggled on|
|`class-off`|String|| optional css class when toggled off |


### Reference
- https://material.io/components/web/catalog/buttons/icon-toggle-buttons## Layout Grid


### Grid

A grid is a container that consists of a group of cells.
Cells get positioned in sequence according to a predefined number of columns.
The grid and cells are not styled in any way, serving only for alignment and 
positioning of elements.


```html
<mdc-layout-grid>
  <mdc-layout-cell>
    <p>Cell 1</p>
  </mdc-layout-cell>
  <mdc-layout-cell>
    <p>Cell 2</p>
  </mdc-layout-cell>
  <mdc-layout-cell>
    <p>Cell 3</p>
  </mdc-layout-cell>
</mdc-layout-grid>
```

Grid can define its own max-width or designate its columns to be a certain width. 

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`fixed-column-width`| Boolean |  | wether columns have fixed width  |


The grid has 12 columns in desktop mode (>= 840px), 8 columns in tablet mode
(>= 480px), and 4 columns in phone mode (< 480px).

Layout grids set default margins and gutters to 24px on desktop, 16px on tablet 
and phone, according to the Material Design spec.


### Cells

Cells specify how many columns to span (the default is 4).
Cells are placed side by side until there is no more room, 
then the next cell is placed at the beginning of the next row.

```html
  <mdc-layout-grid>
    <mdc-layout-cell desktop=3 tablet=3 >
      Cell
    </mdc-layout-cell>
    <mdc-layout-cell desktop=3 tablet=5 align="top" >
      Top
    </mdc-layout-cell>
    <mdc-layout-cell desktop=3 tablet=5 align="middle">
      Middle
    </mdc-layout-cell>
    <mdc-layout-cell desktop=3 tablet=3 align="bottom">
      Bottom
    </mdc-layout-cell>
  </mdc-layout-grid>
```


| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`span`| Number| 4 | how many columns to span from 1 to 12  |
|`phone`|Number| 4 | how many columns to span in phone mode  |
|`tablet`|Number| 4 | how many columns to span in tablet mode |
|`desktop`|Number | 4 | how many columns to span in desktop mode  |
|`align`| String || wether cell content is aligned to the `top`, `bottom` or `middle` |
|`order`| Number || cell order from 1 to 12 |

### Nesting

When your contents need extra structure that cannot be supported by single
layout grid, you can nest layout grid within each other with `mdc-layout-inner-grid`


```html
<mdc-layout-grid>
  <mdc-layout-cell>
    <mdc-layout-inner-grid>
      <mdc-layout-cell>
        <p>Second Level</p>
      </mdc-layout-cell>
      <mdc-layout-cell>
        <p>Second Level</p>
      </mdc-layout-cell>
    </mdc-layout-inner-grid>
  </mdc-layout-cell>
  <mdc-layout-cell>
    <p>First Level</p>
  </mdc-layout-cell>
  <mdc-layout-cell>
    <p>First Level</p>
  </mdc-layout-cell>
</mdc-layout-grid>
```

> However, Material guideline do not recommend have a deeply nested grid since
it might means a over complicated UX.

### Customizing the Grid


The max width,  fixed column width, margins, gutters and spans can be customized
with css custom properties :

```css
:root {
  --mdc-layout-grid-column-width-desktop: 84px;
  --mdc-layout-grid-margin-desktop: 40px;
  --mdc-layout-grid-gutter-tablet: 16px;
  --mdc-layout-grid-gutter-phone: 8px;
}
```

or sass mixins :

```scss
.my-grid {
  @include mdc-layout-grid-inner(desktop, 16px, 16px);
}

.my-cell {
  @include mdc-layout-grid-cell(desktop, 4, 16px);
}

```

see MDC reference documentation for more: 
https://material.io/components/web/catalog/layout-grids






## Lists

### Basic List

```html
<mdc-list>
  <mdc-list-item>Single-line item</mdc-list-item>
  <mdc-list-item>Single-line item</mdc-list-item>
  <mdc-list-item>Single-line item</mdc-list-item>
</mdc-list>
```

### Props

| prop | Type | Default | Description |
|-------|------|---------|-------------|
|`dense`|Boolean|| dense style |
|`bordered`|Boolean|| bordered style |
|`two-line`|Boolean|| two-line style |
|`avatar`|Boolean|| set avatar style list |


### Dense List

```html
<mdc-list dense>
  <mdc-list-item>Dense item</mdc-list-item>
  <mdc-list-item>Dense item</mdc-list-item>
  <mdc-list-item>Dense item</mdc-list-item>
</mdc-list>
```
### Bordered List

```html
<mdc-list bordered>
  <mdc-list-item>Bordered item</mdc-list-item>
  <mdc-list-item>Bordered item</mdc-list-item>
  <mdc-list-item>Bordered item</mdc-list-item>
</mdc-list>
```

### Two-line lists

To insert a second line, set the slot attribute to `secondary`  

```html
<mdc-list two-line>
  <mdc-list-item>
    <span>First Line</span>
    <span slot="secondary">Second Line</slot>
  </mdc-list-item>
  <mdc-list-item>
    <span>First Line</span>
    <span slot="secondary">Second Line</slot>
  </mdc-list-item>
</mdc-list>
```

### List “Detail” Elements

To insert a detail, set the slot attribute to `start-detail` or `end-detail`

```html
<mdc-list>
  <mdc-list-item>
    <i slot="start-detail" class="material-icons">favorite_border</i>
    With start details
  </mdc-list-item>
  <mdc-list-item>
    With end details
    <i slot="end-detail" class="material-icons">star_border</i>
  </mdc-list-item>
</mdc-list>
```

### Avatar start detail


```html
<mdc-list avatar>
  <mdc-list-item>
    <img slot="start-detail" src="/users/1/profile_pic.png"
         width="56" height="56" alt="Picture of Janet Perkins">
    Janet Perkins
  </mdc-list-item>
  <mdc-list-item>
    <img slot="start-detail" src="/users/2/profile_pic.png"
         width="56" height="56" alt="Picture of Peter Carlsson">
    Peter Carlsson
  </mdc-list-item>
</mdc-list>
```

### List Groups & Dividers

```html
  <mdc-list>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-divider />
    <mdc-list-item>Single-line item</mdc-list-item>
  </mdc-list>
```

> for avatar list, add the `inset` attribute to `mdc-list-divider`

```html
<mdc-list avatar>
  <mdc-list-item>
    <img slot="start-detail" src="/users/1/profile_pic.png"
         width="56" height="56" alt="Picture of Janet Perkins">
    Janet Perkins
  </mdc-list-item>
  <mdc-list-divider inset />
  <mdc-list-item>
    <img slot="start-detail" src="/users/2/profile_pic.png"
         width="56" height="56" alt="Picture of Peter Carlsson">
    Peter Carlsson
  </mdc-list-item>
</mdc-list>
```


### List Groups

```html
<mdc-list-group>
  <mdc-list-group-header>Group 1</mdc-list-group-header>
  <mdc-list>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-item>Single-line item</mdc-list-item>
  </mdc-list>
  <mdc-list-group-divider />
  <mdc-list-group-header>Group 2</mdc-list-group-header>
  <mdc-list>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-item>Single-line item</mdc-list-item>
    <mdc-list-item>Single-line item</mdc-list-item>
  </mdc-list>
</mdc-list-group>
```

### Reference
- https://material.io/components/web/catalog/lists
## Menus


```html
<mdc-menu-anchor>
  <mdc-button raised @click="showMenu">Open Menu</mdc-button>
  <mdc-menu ref="menu" @select="onSelect" @cancel="onCancel">
    <mdc-menu-item>A Menu Item</mdc-menu-item>
    <mdc-menu-item>Another Menu Item</mdc-menu-item>
    <mdc-menu-item disabled>Disabled Menu Item</mdc-menu-item>
    <mdc-menu-divider>Another Menu Item</mdc-menu-divider>
    <mdc-menu-item>Parted Menu Item</mdc-menu-item>
  </mdc-menu>
</mdc-menu-anchor>
```

```javascript
var vm = new Vue({
  methods: {
    showMenu () {
      this.$refs.menu.show()
    },
    onSelect (selected) {
      console.log('selected index: ' + selected.index)
    },
    onCancel () {
      console.log('menu cancelled')
    },
  }
})
```

### Positioning

The menu can either be positioned manually, or automatically, by anchoring it to an element.

The anchor is a wrapper element that contains the actual visible element to attach to:

```html
<mdc-menu-anchor>
  <mdc-button>Menu</mdc-button>
  <mdc-menu >
    <!-- ... -->
  </mdc-menu>
</mdc-menu-anchor>
```

> for manual positioning see  https://material.io/components/web/catalog/menus/#manual-positioning


### Props

#### mdc-menu

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`open-from-top-left`|Boolean| false | overrides opening point |
|`open-from-top-right`|Boolean| false | overrides opening point |
|`open-from-bottom-left`|Boolean| false | overrides opening point |
|`open-from-bottom-right`|Boolean| false | overrides opening point |

#### mdc-menu-item
| props | Type | Default | Description |
|-------|------|---------|-------------|
|`:disabled`|Boolean| false | wether item is disabled |



### Events 
| props | arg | Description |
|-------|-----|-------------|
|`@select`| `{ index: Number, item: HTMLElement }` | emited when a menu item is selected   |
|`@cancel`| | emited when menu is cancelled   |

> select event data specisfies index and item :  


### Methods

- `open({focusIndex: number} = {}) => void`  
Opens the menu. Takes an options object containing a focusIndex property that 
specifies the index of the menu item to be focused.
If the options object or focusIndex is omitted, no menu item will be focused.

- `close() => void`  
Closes the menu.

### Reference
- https://material.io/components/web/catalog/menus
## Radio

```html
<mdc-radio v-model="answer" label="Yes for sure"  />
<mdc-radio v-model="answer" label="definitely NO!" />
<mdc-radio v-model="answer" label="I guess"  checked />

<p>Answer:  {{ answer }}</p>
```

```javascript
var vm = new Vue({
  data: {
    answer: null
  }
})
```

### props

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`label`| String|static| radio label |
|`align-end`| Boolean|| align the radio after the label |
|`name`|String|| radio group name  |
|`value`|String| `label`| radio value, defaults to label value if any |
|`checked`|Boolean|| whether this radio is selected by default |
|`:disabled`| Boolean|| whether the radio is disabled |
|`v-model`| String || tracks selected radio's value |

### Reference
- https://material.io/components/web/catalog/input-controls/radio-buttons


## Snackbar


```html
<mdc-snackbar />
```


By default, `mdc-snackbar` listens to `vm.$root` for the `'show-snackbar'` event.
To show the snackbar, emit the event passing the _snackbar data object_
```javascript
vm.$mdc.$emit('show-snackbar', { message: 'A message' })
```

You can also specify an action handler:
```javascript
vm.$mdc.$emit('show-snackbar', { 
  message: 'A message with action',
  actionText: 'undo',
  actionHandler: function () {
    //... 
  }
})

```

Alternatively, you can also use the `show` method to trigger the display of the 
snackbar

```html
<mdc-snackbar ref="snackbar"/>
```

```javascript
vm.$refs.snackbar.show({ message: 'Message' })

```


### snackbar data object

The event and `show` method takes an object for snackbar data. The table below shows the
properties and their usage.

| Property | Effect | Remarks | Type |
|-----------|--------|---------|---------|
| message   | The text message to display. | Required | String |
| timeout   | The amount of time in milliseconds to show the snackbar. | Optional (default 2750) | Integer |
| actionHandler | The function to execute when the action is clicked. | Optional | Function |
| actionText | The text to display for the action button. | Required if actionHandler is set |  String |
| multiline | Whether to show the snackbar with space for multiple lines of text | Optional |  Boolean |
| actionOnBottom | Whether to show the action below the multiple lines of text | Optional, applies when multiline is true |  Boolean |


### props

| props | Type | Default | Description |
|-------|------|---------|-------------|
| `event` | String | default `show-snackbar` | specifies the name of the event the snackbar listens to.| 
| `event-source`|Vue| `vm.$root` | specifies the source of the event. must be a vue instance or component|
| `dismisses-on-action` |Boolean| true| Whether the snackbar will be dimissed when the user presses the action button.  |


### methods

| method | Description |
|--------|-------------|
| `show(data)` |  trigger the display of a message with optional action.| 

### Reference
- https://material.io/guidelines/components/snackbars-toasts.html
- https://material.io/components/web/catalog/snackbars/



## Switch

the switch component is rendered as an input with checkbox type

```html
<mdc-switch  :label="label" v-model="checked" />
```

```javascript
var vm = new Vue({
  data: {
    label: 'This is a switch',
    checked: true
  }
})
```

### props

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`checked`|Boolean|| whether the checkbox is checkecked, bind with `v-model` |
|`disabled`| Boolean|| whether the checkbox is disabled |
|`label`| String|| checkbox label |
|`align-end`| Boolean|| align the checkbox after the label |
|`value`|String| `'on'`| checkbox value |



### Reference
- https://material.io/components/web/catalog/input-controls/switches/
- https://material.io/guidelines/components/selection-controls.html#selection-controls-switch

## Textfields

### Single-line
```html
<mdc-textfield v-model="text" label="Hint text" />
```

```javascript
var vm = new Vue({
  data: {
    text: ""
  }
})

```


### Help text
```html
<mdc-textfield v-model="text" label="Hint text"  helptext="Help text...">
```

### Full width
```html
<mdc-textfield v-model="text" label="Hint text" />
```
  
### Multiline
```html
<mdc-textfield v-model="text" label="Hint text" multiline rows="8", cols="40" />
```

### Validation

<mdc-textfield type="password" label="Password"
  required minlength=8 maxlength=10
  helptext="passord must be 8 to 10 characters"
  helptext-persistent helptext-validation
  v-model="password" />

### props

| props | Type | default | Description |
|-------|------|---------|-------------|
|`v-model`| String || binds textfield value |
|`label`| String | | hint text |
|`helptext`| String | |  help text |
|`helptext-persistent`| Boolean | | whether help text is persistent |
|`helptext-validation`| Boolean | | whether help text is a validation  |
|`required`| Boolean | |  validation: whether this field is required|
|`minlength`| [Number, String] | |  validation: minimal length|
|`maxlength`| [Number, String] | |  validation: max length|
|`size`| [Number, String] | 20 |  textfield size (chars) |
|`fullwidth`| Boolean | | whether the textfield is full width |
|`multiline`| Boolean | | whether the textfield is multiline  |
|`rows`| [Number, String] | 8 | multiline: number of rows |
|`cols`| [Number, String] | 40 |multiline: number of columns  |
|`:disabled`| [Number, String] | | binds to disabled state  |


### Reference
- https://material.io/components/web/catalog/input-controls/text-fields/

## Toolbar

```html
<mdc-toolbar>
  <mdc-toolbar-row>
    <mdc-toolbar-section align-start >
      <mdc-toolbar-icon-menu event="toggle-drawer"></mdc-toolbar-icon-menu>
      <mdc-toolbar-title>Title</mdc-toolbar-title>
    </mdc-toolbar-section>
    <mdc-toolbar-section align-end>
      <mdc-toolbar-icon event="show-help">help</mdc-toolbar-icon>
    </mdc-toolbar-section>
  </mdc-toolbar-row>
</mdc-toolbar>
```


### Toolbars

`mdc-toolbar` acts as a container for multiple rows containing items such as
application title, navigation menu, and tabs, among other things.
Toolbars scroll with content by default, but support fixed behavior as well.


| props | Type | Default | Description |
|-------|------|---------|-------------|
|`fixed`|Boolean|| wether the toolbar is fixed |
|`waterfall`| String|false| wether the toolbar is waterfal |
|`fixed-lastrow`| Boolean|false| wether the toolbar is fixed for lastrow |
|`flexible`|Boolean|false| wether the toolbar is flexible |
|`flexible-default`|Boolean| true | if flexible, apply default material design behaviour |

When using the fixed pattern, a persistent elevation is added to toolbar.
When using the waterfall pattern, a toolbar will have no elevation when the page
is scrolled to the top, and gain elevation when a user begins to scroll down the
page. Toolbars also support anchored only last row at the top behavior.
For toolbars with this modifier, only the last row will be anchored at the top,
while the rest of toolbar scrolls off.

Flexible behavior can be added to mdc-toolbar, where the height of the toolbar
changes as the user scrolls. Flexible is defined as a modifier class of toolbar
but not a standalone component. Toolbars using this modifier will have
additional height added to their first rows.

### Section

MDC Toolbars can accommodate multiple sections using the wrapper `mdc-toolbar-section`

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`align-start`|Boolean|false| wether the section aligns to start |
|`align-end`|Boolean|false| wether the section aligns to end |
|`shrink-to-fit`|Boolean|false| wether the section shrinks to fit |

Toolbar sections are aligned to the toolbar’s center. You can change this 
behavior by applying `align-start` or `align-end` to align the sections to the 
start or the end of the toolbar (respectively).


### Rows

MDC Toolbars can accommodate multiple rows using the wrapper `mdc-toolbar-row`

```html
<mdc-toolbar>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
</mdc-toolbar>
```

### Title

You can use the `mdc-toolbar-title` wrapper to style toolbar text representing 
a page’s title, or an application name.


### Icons

- `mdc-toolbar-icon-menu` wraps the left most icon in mdc-toolbar usually to 
the left of mdc-toolbar-title. It renders as material menu icon by default

- `mdc-toolbar-icon` wraps any icons placed on the right side of an
mdc-toolbar.

| props | Type | Default | Description |
|-------|------|---------|-------------|
|`event`|String| null | event to emit on the vm.$mdc hub |

> if the `event` property is not specified, use @click to cactch click events


### Fixed toolbars

```html
<mdc-toolbar fixed>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
</mdc-toolbar>
```

### Waterfall toolbar

Waterfall toolbar is initially static and has no elevation, and then when the
user starts scrolling becomes fixed and gains elevation.

```html
<mdc-toolbar waterfall>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
</mdc-toolbar>
```

### Fixed last row toolbars

The toolbars will anchor only the last row to the top.

```html
<mdc-toolbar fixed-lastrow>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
  <mdc-toolbar-row>
    <!-- fixed row -->
  </mdc-toolbar-row>
</mdc-toolbar>
```

### Flexible toolbars

With flexible behavior the toolbar height changes as the user scrolls. 

```html
<mdc-toolbar flexible>
  <mdc-toolbar-row>
    <!-- ... -->
  </mdc-toolbar-row>
  <mdc-toolbar-row>
    <!-- fixed row -->
  </mdc-toolbar-row>
</mdc-toolbar>
```

For the most common use case of flexible headers, the default behavior is as
follow :

- Flexible has a fixed initial height 4 times the default size of mdc-toolbar-row.
- When it has `flexible-default` behavior, it further defines the background and title movement behavior.

refer to [MDC Documentation](https://material.io/components/web/catalog/toolbar/#flexible-toolbar-requires-javascript) to customize.


### Reference
- https://material.io/components/web/catalog/toolbar
## Typography

The mdc-typography components defines basic properties for text, such as the 
typeface and antialiasing settings.

```html
<mdc-display>Display</mdc-display>
<mdc-headline>Headline</mdc-headline>
<mdc-title>Title <mdc-caption>Caption</mdc-caption></mdc-title>
<mdc-subheading>Subheading</mdc-subheading>
<mdc-body>Body</mdc-body>
```

>  mdc-typography componentsshould only be used in a text context; using this 
property on UI elements such as buttons may cause them to be positioned incorrectly.

> Material Design typography uses the Roboto font. mdc-typography only uses 
300, 400 and 500.



### mdc-display

```html
<mdc-display typo='display4'>Display4</mdc-display>
<mdc-display typo='display3'>Display3</mdc-display>
<mdc-display typo='display2'>Display2</mdc-display>
<mdc-display typo='display1'>Display1</mdc-display>
```

| prop | Type | Default | Description |
|-------|------|---------|------------|
|`typo`| String| `display1` | `display1`, `display2`, `display3` or `display4`|

> mdc-display renders as `<h1>`


### mdc-headline

```html
<mdc-headline>Headline</mdc-headline>
```

> mdc-headline renders as `<h1>`


### mdc-subheading

```html
<mdc-subheading typo='subheading2'>Subheading2</mdc-subheading>
<mdc-subheading typo='subheading1'>Subheading1</mdc-subheading>
```

| prop | Type | Default | Description |
|-------|------|---------|------------|
|`typo`| String| `subheading2` | `subheading1` or `subheading2`|

> mdc-subheading renders as `<h2>` (subheading2) or `<h3>` (subheading1)


### mdc-title & mdc-caption

```html
<mdc-title>Title <mdc-caption>Caption</mdc-caption></mdc-title>
```
> mdc-title renders as `<h2>` 
> mdc-caption renders as `<span>`


### mdc-body

```html
<mdc-body typo='body1'>Body1</mdc-body>
<mdc-body typo='body2'>Body2</mdc-body>
```

| prop | Type | Default | Description |
|-------|------|---------|------------|
|`typo`| String| `body1` | `body1` or `body2`|

> mdc-body renders as `<p>`
> use body2 for text calling out something


### Reference

- https://material.io/components/web/catalog/typography/