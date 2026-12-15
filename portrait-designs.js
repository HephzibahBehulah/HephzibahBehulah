/* All designs are rendered locally from the owner's original portrait. */
(() => {
  'use strict';
  const photo = document.getElementById('portrait');
  const canvas = document.getElementById('portrait-canvas');
  if (!photo || !canvas) return;
  const toggle = document.getElementById('portrait-toggle');
  const controls = document.getElementById('portrait-design-controls');
  const select = document.getElementById('portrait-design');
  const status = document.getElementById('portrait-design-status');
  const modes = ['Character art','Binary code','Braille mosaic','Luminous dots','Pixel studio','Halftone print','Edge trace','Wave engraving','Hologram','Duotone'];
  const palettes = [
    ['Champagne gold','#0b1220','#e5c46e'],['Electric cyan','#061821','#22d3ee'],
    ['Violet orbit','#131025','#bda2ff'],['Emerald signal','#071b17','#69edb3'],
    ['Copper light','#21120c','#ffb382'],['Rose quartz','#21101b','#ffafd1'],
    ['Ice silver','#101923','#e3edf8'],['Solar amber','#1c1608','#ffdc67'],
    ['Ocean blue','#071329','#7db7ff'],['Warm ivory','#211e18','#f4e8cf']
  ];
  const size = 640;
  canvas.width = canvas.height = size;
  const ctx = canvas.getContext('2d');
  const source = document.createElement('canvas');source.width = source.height = size;
  const sample = source.getContext('2d', {willReadFrequently:true});
  let pixels, current = 0, designed = false, drawing = false;
  const rgb = hex => [1,3,5].map(i => parseInt(hex.slice(i,i+2),16));
  const mix = (a,b,t) => a.map((v,i)=>Math.round(v+(b[i]-v)*t));
  function light(x,y) {
    const i=(Math.max(0,Math.min(size-1,y|0))*size+Math.max(0,Math.min(size-1,x|0)))*4;
    return Math.pow((pixels[i]*.2126+pixels[i+1]*.7152+pixels[i+2]*.0722)/255,.7);
  }
  async function prepare() {
    if(pixels)return;
    await photo.decode();
    sample.drawImage(photo,0,0,size,size);
    pixels=sample.getImageData(0,0,size,size).data;
  }
  async function render() {
    if(drawing)return;drawing=true;
    try {
      await prepare();
      const mode=Math.floor(current/10),palette=palettes[current%10],bg=rgb(palette[1]),fg=rgb(palette[2]);
      ctx.fillStyle=palette[1];ctx.fillRect(0,0,size,size);
      ctx.fillStyle=ctx.strokeStyle=palette[2];
      if(mode===0||mode===1) {
        const chars=mode===0?' .,:;irsXA253hMHGS#9B&@':'01';
        ctx.font='bold 11px monospace';ctx.textBaseline='top';
        for(let y=0;y<size;y+=12)for(let x=0;x<size;x+=7) {
          const l=light(x,y),glyph=chars[Math.min(chars.length-1,Math.floor(l*(chars.length-1)))];
          ctx.globalAlpha=.25+.75*l;ctx.fillText(glyph,x,y);
        }
      } else if(mode===2) {
        ctx.font='14px monospace';ctx.textBaseline='top';
        const positions=[[0,0,1],[0,1,2],[0,2,4],[1,0,8],[1,1,16],[1,2,32],[0,3,64],[1,3,128]];
        for(let y=0;y<size;y+=16)for(let x=0;x<size;x+=8) {
          let bits=0;for(const [dx,dy,bit] of positions)if(light(x+dx*4,y+dy*4)>[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5][((y/4+dy)%4)*4+((x/4+dx)%4)]/16)bits|=bit;
          ctx.fillText(String.fromCharCode(0x2800+bits),x,y);
        }
      } else if(mode===3||mode===5) {
        const step=mode===3?8:6;
        for(let y=step/2;y<size;y+=step)for(let x=step/2;x<size;x+=step) {
          const l=light(x,y);ctx.beginPath();ctx.arc(x,y,Math.max(.15,l*step*.49),0,Math.PI*2);ctx.fill();
        }
      } else if(mode===4) {
        for(let y=0;y<size;y+=10)for(let x=0;x<size;x+=10) {
          const c=mix(bg,fg,Math.round(light(x+5,y+5)*5)/5);ctx.fillStyle=`rgb(${c.join(',')})`;ctx.fillRect(x+1,y+1,8,8);
        }
      } else if(mode===6) {
        for(let y=2;y<size-2;y+=3)for(let x=2;x<size-2;x+=3) {
          const edge=Math.abs(light(x+2,y)-light(x-2,y))+Math.abs(light(x,y+2)-light(x,y-2));
          ctx.globalAlpha=Math.min(1,edge*4);ctx.fillRect(x,y,2,2);
        }
      } else if(mode===7) {
        ctx.lineWidth=1.2;
        for(let y=4;y<size-4;y+=6) {
          for(let x=0;x<size;x+=6) {
            const l=light(x,y);ctx.globalAlpha=.08+.92*l;ctx.beginPath();
            ctx.moveTo(x,y+(1-l)*2.5*Math.sin(x*.52));
            ctx.lineTo(x+3,y+(1-l)*2.5*Math.sin((x+3)*.52));
            ctx.lineTo(x+6,y+(1-l)*2.5*Math.sin((x+6)*.52));ctx.stroke();
          }
        }
      } else {
        const image=ctx.createImageData(size,size);
        for(let y=0;y<size;y++)for(let x=0;x<size;x++) {
          let l=light(x,y);l=mode===9?Math.round(l*4)/4:l*(y%4===0?.55:1);
          const c=mix(bg,fg,l),i=(y*size+x)*4;
          image.data[i]=c[0];image.data[i+1]=c[1];image.data[i+2]=c[2];image.data[i+3]=255;
        }ctx.putImageData(image,0,0);
        if(mode===8) {
          ctx.globalAlpha=.15;ctx.lineWidth=1;
          for(let x=0;x<size;x+=40){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,size);ctx.stroke();}
        }
      }
      ctx.globalAlpha=1;
      const label=`${modes[mode]} · ${palette[0]}`;
      canvas.setAttribute('aria-label',`Portrait of Isaac Oluwole Adigun: ${label}`);
      status.textContent=`${String(current+1).padStart(3,'0')} / 100 · ${label}`;
      select.value=String(current);
      canvas.dataset.design=String(current);
    } catch(error) {
      designed=false;showOriginal();status.textContent='Designs could not load. The original portrait is available.';
    } finally {drawing=false;}
  }
  function showOriginal() {
    photo.hidden=false;canvas.hidden=true;controls.hidden=true;
    toggle.textContent='Explore 100 portrait designs';toggle.setAttribute('aria-pressed','false');
    status.textContent='Original portrait · Isaac Oluwole Adigun';
  }
  async function showDesign(index=current) {
    current=(index+100)%100;designed=true;photo.hidden=true;canvas.hidden=false;controls.hidden=false;
    toggle.textContent='View original portrait';toggle.setAttribute('aria-pressed','true');await render();
  }
  modes.forEach((mode,i)=>{
    const group=document.createElement('optgroup');group.label=mode;
    palettes.forEach((palette,j)=>{const option=document.createElement('option');option.value=String(i*10+j);option.textContent=`${i*10+j+1}. ${palette[0]}`;group.append(option)});
    select.append(group);
  });
  toggle.addEventListener('click',()=>{if(designed){designed=false;showOriginal()}else showDesign()});
  select.addEventListener('change',()=>showDesign(Number(select.value)));
  document.getElementById('portrait-previous').addEventListener('click',()=>showDesign(current-1));
  document.getElementById('portrait-next').addEventListener('click',()=>showDesign(current+1));
  document.getElementById('portrait-random').addEventListener('click',()=>{
    const value=crypto.getRandomValues(new Uint32Array(1))[0];showDesign(current+1+value%99);
  });
  document.getElementById('portrait-save').addEventListener('click',()=>{
    if(drawing)return;
    const link=document.createElement('a');link.download=`Isaac-Adigun-portrait-${String(current+1).padStart(3,'0')}.png`;
    link.href=canvas.toDataURL('image/png');link.click();
  });
})();
