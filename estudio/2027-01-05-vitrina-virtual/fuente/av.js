import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
// Persona 3D (CC0, MakeHuman/MPFB) que hace de "cámara" del probador
export async function crear(W,H){
  const gl=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});gl.setSize(W,H,false);gl.outputColorSpace=T.SRGBColorSpace;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.05;gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap
  const sc=new T.Scene,cam=new T.PerspectiveCamera(30,W/H,.05,20);sc.environment=new T.PMREMGenerator(gl).fromScene(new RoomEnvironment,.05).texture;sc.environmentIntensity=.55
  // fondo: sala cálida desenfocada
  const c=document.createElement('canvas');c.width=512;c.height=910;const x=c.getContext('2d');let g=x.createLinearGradient(0,0,512,910);g.addColorStop(0,'#e9dccb');g.addColorStop(1,'#b99f86');x.fillStyle=g;x.fillRect(0,0,512,910);x.filter='blur(16px)'
  x.fillStyle='#fff6e2';x.fillRect(20,90,150,360);x.fillStyle='#d9c6ae';x.fillRect(90,90,8,360);x.fillStyle='#8c6a4f';x.fillRect(360,300,190,18);x.fillRect(360,470,190,18);for(const[a,b,w,h,q]of[[375,220,26,80,'#4b7a78'],[405,235,22,65,'#c9713f'],[432,210,28,90,'#efe5d5'],[380,400,60,70,'#5d7f4e'],[455,390,40,80,'#d9a441']]){x.fillStyle=q;x.fillRect(a,b,w,h)}x.fillStyle='#7d8f6a';x.beginPath();x.ellipse(30,640,90,170,.3,0,7);x.fill()
  const bg=new T.CanvasTexture(c);bg.colorSpace=T.SRGBColorSpace;sc.background=bg
  const k=new T.DirectionalLight(0xfff1de,2.1);k.position.set(-1.2,2.6,2.2);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-.5,right:.5,top:.5,bottom:-.5,near:.5,far:6});k.shadow.bias=-.0004;k.shadow.normalBias=.004;k.shadow.radius=6
  const r=new T.DirectionalLight(0xbfd8ff,1);r.position.set(1.8,1.9,-1);sc.add(k,k.target,r)
  const o=(await new GLTFLoader().loadAsync('/w/mpfb.glb')).scene;sc.add(o);const B={},M=[]
  o.traverse(n=>{if(n.isBone)B[n.name]=n;if(n.isMesh){n.frustumCulled=false;n.castShadow=n.receiveShadow=true;if(n.morphTargetDictionary)M.push(n);const m=n.material;m.envMapIntensity=1;if(m.map)m.map.anisotropy=8
    const tin=(m,f)=>{const i=m.map.image,c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d');x.filter=f;x.drawImage(i,0,0);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.flipY=m.map.flipY;t.wrapS=m.map.wrapS;t.wrapT=m.map.wrapT;t.anisotropy=8;m.map=t}
    if(/suit/.test(m.name)){tin(m,'grayscale(1) contrast(.55) brightness(1.75)');m.color.set('#e8b04a');m.roughness=.9}
    if(/pony/.test(m.name)){tin(m,'saturate(.75) brightness(.62)');m.roughness=.6}
    if(/poly/.test(m.name))tin(m,'hue-rotate(18deg) saturate(.55) brightness(1.25)')
    if(/body/.test(m.name)){m.color.setRGB(.86,.66,.52);m.roughness=.55;m.metalness=0}
    if(/lash|brow|pony/.test(m.name)){if(/pony/.test(m.name)){m.transparent=false;m.alphaTest=.35;m.alphaToCoverage=true}else{m.transparent=true;m.alphaTest=.02;m.depthWrite=false;m.color.set('#2a1a12')}m.side=T.DoubleSide;n.castShadow=/pony/.test(m.name)}
    if(/poly/.test(m.name)){m.roughness=.12}}})
  o.updateMatrixWorld(true);const h=B.Head.getWorldPosition(new T.Vector3);window.HB=Object.keys(B)
  k.target.position.copy(h);k.position.add(new T.Vector3(h.x,h.y-1.6,h.z))
  const base={};for(const n of['Head','Neck','Spine2','Neck1','LeftEye','RightEye','LeftArm','RightArm'])if(B[n])base[n]=B[n].quaternion.clone()
  const up=B.Neck||B.Head,qq=new T.Quaternion,ee=new T.Euler
  const gira=(b,rx,ry,rz)=>{if(!B[b])return;const pw=B[b].parent.getWorldQuaternion(new T.Quaternion),w=qq.setFromEuler(ee.set(rx,ry,rz,'YXZ')).clone();B[b].quaternion.copy(pw.clone().invert().multiply(w).multiply(pw).multiply(base[b]))}
  const mor=(n,v)=>M.forEach(m=>{const i=m.morphTargetDictionary[n];if(i!==undefined)m.morphTargetInfluences[i]=v})
  return{gl,h,pinta(p){
    const{yaw=0,pit=0,rol=0,son=.3,par=0,ceja=0,mira=0,dx=0,dy=.09,dist=1}=p
    B.LeftArm&&gira('LeftArm',0,0,-1.1);B.RightArm&&gira('RightArm',0,0,1.1)
    gira('Neck',pit*.35,yaw*.35,rol*.4);o.updateMatrixWorld(true);gira('Head',pit*.65,yaw*.65,rol*.6)
    for(const s of['Left','Right']){mor('mouthSmile'+s,son);mor('cheekSquint'+s,son*.5);mor('eyeSquint'+s,son*.25);mor('eyeBlink'+s,par);mor('browOuterUp'+s,ceja)}mor('browInnerUp',ceja*.6)
    mor('eyeLookOutLeft',Math.max(0,mira));mor('eyeLookInRight',Math.max(0,mira));mor('eyeLookInLeft',Math.max(0,-mira));mor('eyeLookOutRight',Math.max(0,-mira))
    cam.position.set(h.x+dx,h.y+dy,h.z+dist);cam.lookAt(h.x+dx,h.y+dy,h.z);gl.render(sc,cam);return gl.domElement}}}
window.crear=crear
