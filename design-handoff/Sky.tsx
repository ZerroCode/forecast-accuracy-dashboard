import { useEffect, useState, type CSSProperties } from 'react'
import './sky.css'

export const scenes = [
  ['rain','Rain'],['snow','Snow'],['day','Clear day'],['night','Clear night'],
  ['cloud','Cloudy'],['fog','Fog'],['sunrise','Sunrise'],['sunset','Sunset'],
] as const
export type Scene = typeof scenes[number][0]
export type Phase = 'morning'|'afternoon'|'evening'|'night'
export function getWeather(code:number, day:boolean, phase:Phase, horizon:Scene|null): [Scene,string] {
  if ([71,73,75,77,85,86].includes(code)) return ['snow',code===71?'Light snow':'Snow']
  if ([45,48].includes(code)) return ['fog','Fog']
  if (code>=51) return ['rain',code>=95?'Thunderstorms':[51,53,55,61,80].includes(code)?'Light rain':'Rain']
  if (code>=2) return ['cloud',code===2?'Partly cloudy':'Cloudy']
  return [horizon??(day&&phase!=='night'?'day':'night'),code===1?'Mostly clear':day?'Sunny':'Clear']
}
type SkyState = { scene:Scene; phase:Phase; dark:boolean }
const scatter=(i:number,salt:number)=>{
  const value=Math.sin((i+1)*12.9898+salt*78.233)*43758.5453
  return value-Math.floor(value)
}
function SceneLayer({scene,phase,dark}:{scene:Scene;phase:Phase;dark:boolean}) {
  const count=scene==='rain'?144:scene==='snow'?84:scene==='night'?110:0
  const horizon=scene==='sunrise'||scene==='sunset'
  return <div className={`live-sky scene-${scene} phase-${phase}`} data-tonal={dark?'dark':'light'}>
    <div className="sky-cloud-plate"/><div className="sky-cloud-veil"/>
    <div className="sky-horizon"/>
    {scene==='day'&&<div className="natural-sun"/>}
    {scene==='night'&&<div className="natural-moon"><span/></div>}
    {horizon&&<div className="natural-horizon"/>}
    {scene==='fog'&&<div className="fog-lines"><span/><span/><span/></div>}
    {count>0&&<div className="precipitation">{Array.from({length:count},(_,i)=>{
      const near=i%3===0
      return <i key={i} className={near?'near':'far'} style={{'--x':`${scatter(i,1)*115-4}%`,'--y':`${scatter(i,2)*115-22}%`,'--time':`${scene==='rain'?(near?.66:1.05)+scatter(i,3)*.64:scene==='snow'?(near?7:12)+scatter(i,3)*8:3+scatter(i,3)*6}s`,'--lag':`${-scatter(i,4)*22}s`,'--size':`${.6+scatter(i,5)*(near?3.5:1.65)}px`,'--streak':`${(near?40:17)+scatter(i,6)*(near?42:26)}px`} as CSSProperties}/>
    })}</div>}
    {scene==='rain'&&<div className="rain-ripples">{[15,37,64,83].map((x,i)=><i key={x} style={{left:`${x}%`,bottom:`${4+i%2*4}%`,animationDelay:`${i*-1.7}s`}}/>)}</div>}
  </div>
}
export function Sky({scene,phase,dark}:{scene:Scene;phase:Phase;dark:boolean}) {
  const [layers,setLayers]=useState<{current:SkyState;previous:SkyState|null}>({current:{scene,phase,dark},previous:null})
  const current=layers.current
  if(current.scene!==scene||current.phase!==phase||current.dark!==dark) setLayers({current:{scene,phase,dark},previous:current})
  useEffect(()=>{
    if(!layers.previous)return
    const timer=window.setTimeout(()=>setLayers(prev=>({...prev,previous:null})),620)
    return ()=>window.clearTimeout(timer)
  },[layers.previous])
  return <div className="sky-stage" aria-hidden="true">
    {layers.previous&&<div className="sky-stack"><SceneLayer {...layers.previous}/></div>}
    <div className="sky-stack sky-in" key={`${current.scene}-${current.phase}-${current.dark}`}><SceneLayer {...current}/></div>
    <div className="sky-scrim"/>
  </div>
}
