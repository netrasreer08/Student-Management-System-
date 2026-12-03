const BASE_URL = import.meta.env.VITE_API_URL || "/api";
async function request(path, options={}) {
  const headers = {...(options.headers || {})};
  const isForm = typeof FormData !== 'undefined' && options.body instanceof FormData;
  if (!isForm) headers["Content-Type"] = "application/json";
  const response = await fetch(`${BASE_URL}${path}`, {...options, headers});
  const text = await response.text(); let data=null; try{data=text?JSON.parse(text):null}catch{data=text}
  if(!response.ok){const details=data&&typeof data==='object'?Object.entries(data).map(([k,v])=>`${k}: ${Array.isArray(v)?v.join(' '):v}`).join(' | '):'Request failed.'; throw new Error(details||`Request failed (${response.status})`)}
  return data;
}
const resource=name=>({list:()=>request(`/${name}/`),create:b=>request(`/${name}/`,{method:'POST',body:JSON.stringify(b)}),update:(id,b)=>request(`/${name}/${id}/`,{method:'PATCH',body:JSON.stringify(b)}),remove:id=>request(`/${name}/${id}/`,{method:'DELETE'})});
const upload=(name)=>(id,form)=>request(`/${name}/${id?`${id}/`:''}`,{method:id?'PATCH':'POST',body:form});
export const api={classes:resource('classes'),students:resource('students'),assignments:resource('assignments'),submissions:resource('submissions'),attendance:resource('attendance'),calendar:resource('calendar'),timetable:resource('timetable'),submissionUpload:upload('submissions')};
