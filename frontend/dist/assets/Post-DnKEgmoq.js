import{c as u,d as a,e as c,h as r,w as k,u as s,g as h,f as o,b as g,t as d,i as m,q as p,_ as v,s as f,F as y,x as $}from"./index-DJ8rgCRp.js";import{f as x,_ as b,a as P,u as N,b as C,L as _}from"./LoadError-Dge0jxPU.js";/**
 * @license @lucide/vue v1.94.0 - ISC
 *
 * This source code is licensed under the ISC license.
 * See the LICENSE file in the root directory of this source tree.
 */const w={name:"arrow-left",size:24,node:[["path",{d:"m12 19-7-7 7-7",key:"1l729n"}],["path",{d:"M19 12H5",key:"x3x0zl"}]]},z=u(w);/**
 * @license @lucide/vue v1.94.0 - ISC
 *
 * This source code is licensed under the ISC license.
 * See the LICENSE file in the root directory of this source tree.
 */const D={name:"chevron-left",size:24,node:[["path",{d:"m15 18-6-6 6-6",key:"1wnfg3"}]]},R=u(D);/**
 * @license @lucide/vue v1.94.0 - ISC
 *
 * This source code is licensed under the ISC license.
 * See the LICENSE file in the root directory of this source tree.
 */const L={name:"chevron-right",size:24,node:[["path",{d:"m9 18 6-6-6-6",key:"mthhwq"}]]},O=u(L);/**
 * @license @lucide/vue v1.94.0 - ISC
 *
 * This source code is licensed under the ISC license.
 * See the LICENSE file in the root directory of this source tree.
 */const S={name:"clock",size:24,node:[["circle",{cx:"12",cy:"12",r:"10",key:"1mglay"}],["path",{d:"M12 6v6l4 2",key:"mmk7yg"}]]},B=u(S),F={class:"post-nav","aria-label":"Навигация по статьям"},V=["disabled"],q=["disabled"],T={__name:"PostNavigation",props:{prev_id:[Number,String],next_id:[Number,String]},setup(t){return(e,n)=>{const l=g("RouterLink");return a(),c("nav",F,[r(l,{class:"all-posts",to:"/blog"},{default:k(()=>[r(s(z),{size:18}),n[2]||(n[2]=h(" Все статьи"))]),_:1}),o("button",{disabled:t.prev_id==null,"aria-label":"Предыдущая статья",title:"Предыдущая статья",onClick:n[0]||(n[0]=i=>e.$router.push({name:"Post",params:{id:t.prev_id}}))},[r(s(R),{size:20})],8,V),o("button",{disabled:t.next_id==null,"aria-label":"Следующая статья",title:"Следующая статья",onClick:n[1]||(n[1]=i=>e.$router.push({name:"Post",params:{id:t.next_id}}))},[r(s(O),{size:20})],8,q)])}}},E={class:"story"},M={class:"meta"},U={key:0,class:"tag"},j={key:1,class:"read-time"},A={class:"story-text"},H={__name:"PostContent",props:{post:{type:Object,required:!0}},setup(t){return(e,n)=>{var l;return a(),c("article",E,[o("div",M,[(l=t.post.category)!=null&&l.title?(a(),c("span",U,"#"+d(t.post.category.title),1)):m("",!0),o("span",null,d(s(x)(t.post.created_at)),1),t.post.read_time?(a(),c("span",j,[r(s(B),{size:16}),h(" "+d(t.post.read_time)+" мин чтения",1)])):m("",!0)]),o("h1",null,d(t.post.title),1),t.post.image?(a(),p(b,{key:0,image:t.post.image,eager:""},null,8,["image"])):m("",!0),o("p",A,d(t.post.content),1),r(P,{post:t.post},null,8,["post"])])}}},I={},G={role:"status","aria-label":"Загружаем статью"};function J(t,e){return a(),c("div",G,e[0]||(e[0]=[o("div",{class:"loading skeleton-meta"},null,-1),o("div",{class:"loading skeleton-title"},null,-1),o("div",{class:"loading skeleton-line"},null,-1),o("div",{class:"loading skeleton-photo"},null,-1)]))}const K=v(I,[["render",J]]),Q={class:"wrap narrow reader"},Z={__name:"Post",setup(t){const e=N(),n=$();function l(){n.name==="Post"&&e.fetchCurrentPost(n.params.id)}return f(()=>n.params.id,l,{immediate:!0}),f(()=>{var i;return(i=e.currentPost)==null?void 0:i.title},i=>{i&&n.name==="Post"&&(document.title=i+" — DevNotes")}),(i,W)=>(a(),c("main",Q,[s(e).state===s(_).ERROR||s(e).state===s(_).NOT_FOUND?(a(),p(C,{key:0,missing:s(e).state===s(_).NOT_FOUND,onRetry:l},null,8,["missing"])):s(e).currentPost?(a(),c(y,{key:1},[r(T,{prev_id:s(e).currentPost.prev_id,next_id:s(e).currentPost.next_id},null,8,["prev_id","next_id"]),r(H,{post:s(e).currentPost},null,8,["post"])],64)):(a(),p(K,{key:2}))]))}};export{Z as default};
