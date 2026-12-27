// Busca cada fotograma en un <video> dentro de una ventana offscreen y comprueba cual se captura.
// Uso: electron medir.cjs <carpeta>
const { app, BrowserWindow } = require('electron')
const { readdirSync, writeFileSync } = require('node:fs')
const { join, resolve } = require('node:path')
const { pathToFileURL } = require('node:url')
const dir = resolve(process.argv[2]), W = 1920, H = 1080
app.whenReady().then(async () => {
  writeFileSync(join(dir, 'p.html'), '<body style="margin:0;background:#000"><video muted preload="auto" style="width:100vw;height:100vh;object-fit:cover;display:block"></video>')
  for (const f of readdirSync(dir).filter((x) => /\.(mp4|webm)$/.test(x))) for (const fpsSalida of [30, 24]) {
    const w = new BrowserWindow({ show: false, width: W, height: H, useContentSize: true, enableLargerThanScreen: true,
      webPreferences: { offscreen: { useSharedTexture: false, deviceScaleFactor: 1 }, backgroundThrottling: false } })
    w.setContentSize(W, H); w.webContents.setFrameRate(240)
    await w.loadURL(pathToFileURL(join(dir, 'p.html')).href)
    const fpsVideo = Number(/-(\d+)\./.exec(f)[1])
    const ok = await w.webContents.executeJavaScript(`new Promise(r=>{const v=document.querySelector('video');v.onloadeddata=()=>r(v.duration);v.onerror=()=>r('error '+v.error.message);v.src=${JSON.stringify(pathToFileURL(join(dir, f)).href)}})`)
    if (typeof ok !== 'number') { console.log(f, ok); w.destroy(); continue }
    const total = Math.min(180, Math.floor(ok * fpsSalida) - 2); let malos = 0, tBusca = 0, tCap = 0, repes = 0; const ej = []
    for (let n = 0; n < total; n++) {
      const esperado = Math.floor((n / fpsSalida) * fpsVideo + 1e-6)
      let t = performance.now()
      await w.webContents.executeJavaScript(`new Promise(r=>{const v=document.querySelector('video');const fin=()=>requestAnimationFrame(()=>requestAnimationFrame(r));const t=${(esperado + 0.5) / fpsVideo};if(Math.abs(v.currentTime-t)<1e-4)return fin();v.onseeked=fin;v.currentTime=t})`)
      tBusca += performance.now() - t; t = performance.now()
      let a = (await w.webContents.capturePage()).toBitmap(), b
      for (let i = 0; i < 4; i++) { b = (await w.webContents.capturePage()).toBitmap(); if (b.equals(a)) break; a = b; repes++ }
      tCap += performance.now() - t
      let v = 0
      for (let k = 0; k < 12; k++) if (b[(60 * W + Math.floor((k + 0.5) * W / 12)) * 4 + 1] > 128) v |= 1 << k
      if (v !== esperado) { malos++; if (ej.length < 5) ej.push(`${n}: ${v} en vez de ${esperado}`) }
    }
    console.log(`${f} a ${fpsSalida} FPS: ${malos}/${total} mal | buscar ${(tBusca / total).toFixed(1)} ms | capturar ${(tCap / total).toFixed(1)} ms | repeticiones ${repes}`, ej.join('; '))
    w.destroy()
  }
  app.exit(0)
})
app.on('window-all-closed', () => {})
