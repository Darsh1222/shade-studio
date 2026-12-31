import assert from 'node:assert/strict';
import {averageSkin} from '../dist/skin.js';
const width=60,height=60,mask=new Uint8Array(width*height).fill(3),confidence=new Float32Array(width*height).fill(.99),pixels=new Uint8ClampedArray(width*height*4);
const geometry={oval:[{x:0,y:0},{x:1,y:0},{x:1,y:1},{x:0,y:1}],features:[[{x:.4,y:.4},{x:.6,y:.4},{x:.6,y:.6},{x:.4,y:.6}]]};
for(let y=0;y<height;y++)for(let x=0;x<width;x++){const i=y*width+x;pixels.set([160,110,80,255],i*4);if(y<10){mask[i]=1;pixels.set([10,10,10,255],i*4)}if(x>=24&&x<36&&y>=24&&y<36)pixels.set([255,0,0,255],i*4);if(x>45){confidence[i]=.5;pixels.set([0,255,0,255],i*4)}}
let input={pixels,width,height,mask,maskWidth:width,maskHeight:height,confidence,geometry};let out=averageSkin(input);assert.deepEqual(out.rgb,[160,110,80]);assert(out.count>200);assert.equal(out.used[5*width+20],0,'hair excluded');assert.equal(out.applicationMask[5*width+20],0,'preview excludes hair');assert.equal(out.applicationMask[30*width+30],0,'preview excludes facial features');assert.equal(out.used[30*width+30],0,'feature excluded');assert.equal(out.used[30*width+50],0,'low confidence excluded');assert.equal(out.used[10*width+20],0,'hair boundary excluded');
mask.fill(0);assert.throws(()=>averageSkin(input),/Not enough/);
// Dark skin is eligible; there is no fixed lightness or warm-color threshold.
mask.fill(3);confidence.fill(.99);for(let i=0;i<width*height;i++)pixels.set([45,30,22,255],i*4);out=averageSkin(input);assert.deepEqual(out.rgb,[45,30,22]);
// Channel averaging respects pixel frequency, rather than unique HEX count.
geometry.features=[];for(let y=0;y<height;y++)for(let x=0;x<width;x++)pixels.set(x<30?[100,80,60,255]:[120,100,80,255],(y*width+x)*4);out=averageSkin(input);assert.deepEqual(out.rgb,[110,90,70]);
console.log('Passed: hair, features, confidence, edge rejection, insufficient skin, dark skin, channel averaging.');
