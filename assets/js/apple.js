(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduced && 'IntersectionObserver' in window) {
    const nodes = document.querySelectorAll('main section, .zy-feature, .zy-work-card');
    nodes.forEach((node,index)=>{if(index>0)node.classList.add('zy-reveal')});
    const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('is-visible');observer.unobserve(entry.target)}}),{threshold:.12});
    document.querySelectorAll('.zy-reveal').forEach(node=>observer.observe(node));
  }
  document.querySelectorAll('[data-current-year]').forEach(el=>el.textContent=new Date().getFullYear());
  const button=document.querySelector('[data-zy-menu-button]'),menu=document.querySelector('[data-zy-menu]');
  if(button&&menu)button.addEventListener('click',()=>{const open=menu.classList.toggle('is-open');button.setAttribute('aria-expanded',String(open))});
  document.querySelectorAll('form:not([data-real-endpoint])').forEach(form=>form.addEventListener('submit',event=>{
    event.preventDefault();
    event.stopImmediatePropagation();
    let note=form.querySelector('[data-form-not-configured]');
    if(!note){note=document.createElement('p');note.dataset.formNotConfigured='true';note.setAttribute('role','status');note.className='zy-note';note.textContent='Online enquiry delivery is not connected yet. Please contact Zyntara directly before treating this form as submitted.';form.appendChild(note)}
  },true));
})();