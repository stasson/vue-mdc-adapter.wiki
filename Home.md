> Most of the MDC component are now supported (v0.0.35). 

> The Focus is now on validation and keeping up with MDC updates.


# A [Vue.JS](https://vuejs.org) wrapper around Google's [Material Component for the Web](https://material.io/components/web/).

<img width="150"
src="https://github.com/stasson/vue-mdc-adapter/wiki/img/logo.png" alt="vue_mdc_adapter logo">


The idea behind this **vue_mdc_adapter** is to provide for each MDC component,
the coresponding Vue component based on MDC foundations with full javascript support
for ripples and animations, while: 
- following [MDC's framework integration guidelines](https://material.io/components/web/docs/framework-integration/),
- sticking to the _Vue Spirit_: approachable, versatile, performant.

The goal is not to build a featured UI framework, but to provide the building blocks for one's own apps components.


> This Project is still under active development and there is still a lot to validate
> before we feel confident to freeze the component APIs. We'll try to keep the changes minor.
> Do not hesitate to open [issues](https://github.com/stasson/vue-mdc-adapter/issues) for feedback 
> or if you find any bug.

# Getting Started

> Do not import MDC code or style. MDC is built-in vue-mdc-adapter distribution to avoid 
> version conflicts and for optimization

> **Vue >= 2.2.4** is a peer dependency and must be imported.  

## CDN

```html
<head>
  <!-- import reset material icons, fonts and vue-mdc-adapter stylesheets -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/normalize/7.0.0/normalize.min.css">
  <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css?family=Roboto:300,400,500,700" type="text/css">  
  <link rel="stylesheet" href="https://unpkg.com/vue-mdc-adapter/dist/vue-mdc-adapter.min.css">  
  
  <!-- import vue and then vue-mdc-adapter -->
  <script src="https://unpkg.com/vue"></script>
  <script src="https://unpkg.com/vue-mdc-adapter/dist/vue-mdc-adapter.min.js"></script>
</head>
<body>
  <!-- vue mdc markup -->
<body>
```

## NPM Install
```
npm install --save vue
npm install --save vue-mdc-adapter
```

### Build with webpack:

- ES6 Imports 
```javascript
import Vue from 'vue'
import VueMdcAdapter from 'vue-mdc-adapter'
Vue.use(VueMdcAdapter)
```

- SCSS
```scss
$mdc-theme-primary: #212121;
$mdc-theme-accent: #41B883;
$mdc-theme-background: #fff;

@import "vue-mdc-adapter/components/styles";
```

### or cherry pick a component:

- ES6 Imports 
```javascript
import Vue from 'vue'
import VueMdcButton from 'vue-mdc-adapter/components/button'
Vue.use(VueMdcButton)
```

- SCSS
```scss
@import "vue-mdc-adapter/components/button/mdc-button";
```
