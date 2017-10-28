
- Check project and component development status on the [Projects pages](https://github.com/stasson/vue-mdc-adapter/projects)

- To contribute, follow github [fork & pull request](https://guides.github.com/activities/forking/) workflow 

## Development Setup

> probably better to align on node 6.11 & npm 3.10.10.
```shell
nvm install --lts=boron
```

> get the repo and start the development server
```shell
git clone https://github.com/stasson/vue-mdc-adapter.git
cd vue-mdc-adapter
npm install
npm run dev
```

> before submitting for review, verify your code is working and the production build is fine
```shell
# verify production build
npm run build
```

> repo is setup to follow conventional git commit and comitizen:
```bash
# commit with
git cz
```

> linters are setup to follow `recommended` options

## Components Development Guidelines

### naming

- the adapter component name matches the mdc component css class name, kebab case  
  for example: _mdc_button.vue_ adapts `<button class="mdc-button"> ... </button>` 

- adapter shall be located @ `src/components/[feature]/`   
  where _feature_ matches the  pkg name of the component being wrapped: 
  `@material/[feature]`


### component design and code

- follow [vuejs-component-style-guide](https://pablohpsilva.github.io/vuejs-component-style-guide/#/) as much as possible

- each feature `components/[feature]` package shall be a vue plugin and export the components as well.

```javascript
// components/[feature]/index.js
import VueMDCXyz from './mdc-xyz'

export {VueMDCXyz}

export default {
  install (vm) {
    vm.component('mdc-xyz', VueMDCXyz)
  }
}
```

- when adapting an mdc component do not wrap the mdc component, implement the mdc foundation

- when importing foundation from @material/xxx, import from the foundation module instead of pullingthe full package  
  __don't__  
  ~~`import { MDCCheckboxFoundation } from '@material/checkbox'`~~    
  do  
  `import MDCCheckboxFoundation from '@material/checkbox/foundation'`  

- component option should have a name: `mdc-xyz`



### Doc

- create/update the associated README.md when needed 
- create/update the associated demo.vue when needed

