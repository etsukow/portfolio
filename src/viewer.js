import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';

// The model's hinge is the local X axis of Top.004.
window.init3ds=async function(host,bytes){
 const canvas=document.createElement('canvas');
 const context=canvas.getContext('webgl2',{alpha:true,antialias:true});
 if(!context) return null;
 const renderer=new T.WebGLRenderer({canvas,context,alpha:true,antialias:true});
 const loader=new GLTFLoader();
 const file=bytes ? await loader.parseAsync(bytes,'') : await loader.loadAsync('assets/3ds.glb');
 const root=file.scene, scene=new T.Scene(), device=new T.Group();
 scene.add(device); device.add(root);
 const lid=root.getObjectByName('Top004');
 if(!lid) throw Error('hinge');
 const camera=new T.OrthographicCamera(-1,1,1,-1,.1,18);
 camera.position.z=8;
 const key=new T.DirectionalLight(0xfff8ea,2.1);
 key.position.set(3,5,4);
 const fill=new T.DirectionalLight(0xd1d7ff,1.3);
 fill.position.set(-5,-1,2);
 scene.add(key,fill,new T.HemisphereLight(0xfffafa,0xb6b8cf,1.65));
 lid.rotation.x=0;
 const bounds=new T.Box3().setFromObject(root);
 const center=bounds.getCenter(new T.Vector3());
 const k=1/Math.max(...bounds.getSize(new T.Vector3()).toArray());
 root.position.sub(center);
 device.scale.setScalar(k);
 const screens=['Top_Screen002','Bottom_Screen002'].map((name,i)=>{
  const panel=root.getObjectByName(name);
  const surface=host.querySelector(i?'#lower':'#upper');
  const tex=new T.CanvasTexture(surface);
  tex.colorSpace=T.SRGBColorSpace;
  const mesh=new T.Mesh(new T.PlaneGeometry(i?1.49:1.972,i?1.126:1.208),new T.MeshBasicMaterial({map:tex}));
  mesh.position.z=i?.09:.009;
  mesh.name=i?'play':'fold';
  panel.add(mesh);
  return {surface,tex};
 });
 let lastFrame=-1;
 function drawScreens(revision){
  if(lastFrame===revision)return;
  lastFrame=revision;
  screens.forEach(({tex})=>tex.needsUpdate=true);
 }
 let w=0,h=0;
 function draw(fraction,yaw,on){
  if(!host.clientWidth||!host.clientHeight) return;
  if(w!==host.clientWidth||h!==host.clientHeight){
   w=host.clientWidth;h=host.clientHeight;
   renderer.setPixelRatio(Math.min(1.6,devicePixelRatio));renderer.setSize(w,h,false);
   const ratio=w/h;
   camera.top=.558*Math.max(1,1/ratio);camera.bottom=-camera.top;
   camera.right=camera.top*ratio;camera.left=-camera.right;
   camera.updateProjectionMatrix();
  }
  drawScreens(on);
  lid.rotation.x=Math.PI-fraction*(Math.PI-.57);
  device.rotation.set(.96+fraction*.28,yaw,-.095,'YXZ');
  device.position.set(0,0,0);
  device.updateMatrixWorld(true);
  bounds.setFromObject(device,true).getCenter(center);
  device.position.sub(center);
  renderer.render(scene,camera);
 }
 const caster=new T.Raycaster();
 function hit(x,y){
  caster.setFromCamera(new T.Vector2(x*2-1,1-y*2),camera);
  const result=caster.intersectObject(device,true)[0];
  const obj=result?.object;
  if(!obj)return '';
  if(obj.name==='play')return [result.uv.x,1-result.uv.y];
  if(/Home_Button/.test(obj.name))return 'home';
  if(/Power_Button/.test(obj.name))return 'power';
  if(/X_and_B|X_and_B|X.*B.*Buttons/.test(obj.name))return 'cancel';
  if(/Buttons/.test(obj.name))return 'accept';
  if(/Pad/.test(obj.name)){
   const mid=new T.Box3().setFromObject(obj,true).getCenter(new T.Vector3()).project(camera);
   return x*2-1<mid.x?'prev':'next';
  }
  for(let n=obj;n;n=n.parent)if(n===lid)return 'fold';
  return '';
 }
 canvas.addEventListener('webglcontextlost',()=>{canvas.remove();host.removeAttribute('data-3d')});
 canvas.className='gpu';host.append(canvas);
 return {hit,draw};
};
