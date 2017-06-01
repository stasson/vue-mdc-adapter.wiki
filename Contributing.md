## Components Development Guidelines


### naming

- the adapter component name matches the mdc component css class name, kebab case  
  for example: _mdc_button.vue_ adapts `<button class="mdc-button"> ... </button>` 

- adapter shall be located @ `src/components/[feature]/`   
  where _feature_ matches the  pkg name of the component being wrapped: 
  `@material/[feature]`

### component design and code

- follow [vuejs-component-style-guide](https://pablohpsilva.github.io/vuejs-component-style-guide/#/) as much as possible
- when adapting an mdc component do not wrap the mdc component, implement the mdc foundation
- when importing foundation from @material/xxx, import from the foundation module instead of pullingthe full package  
  __don't__  
  ~~`import { MDCCheckboxFoundation } from '@material/checkbox'`~~    
  do  
  `import MDCCheckboxFoundation from '@material/checkbox/foundation'`  


### Doc
_TODO_

### Bundles
_TODO_