<script setup>
import { onBeforeUnmount, onMounted, ref } from "vue"
import * as THREE from "three"

const host = ref(null)
let stop = () => {}

function mesh(geometry, color, roughness = 0.62) {
  const material = new THREE.MeshStandardMaterial({ color, roughness, metalness: 0.02 })
  const item = new THREE.Mesh(geometry, material)
  item.castShadow = true
  item.receiveShadow = true
  return item
}

onMounted(() => {
  const el = host.value
  if (!el) return

  const scene = new THREE.Scene()
  const frustum = 3.4
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 40)
  camera.position.set(7, 5.6, 7)
  camera.lookAt(0, 0.7, 0)

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true })
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.shadowMap.enabled = true
  el.appendChild(renderer.domElement)

  const ambient = new THREE.AmbientLight(0xf4f6ff, 0.72)
  scene.add(ambient)
  const key = new THREE.DirectionalLight(0xc9d4ff, 1.9)
  key.position.set(-5, 9, 4)
  key.castShadow = true
  key.shadow.mapSize.set(1024, 1024)
  scene.add(key)
  const fill = new THREE.DirectionalLight(0x8aa4ff, 0.5)
  fill.position.set(6, 3, -4)
  scene.add(fill)

  const ground = mesh(new THREE.CircleGeometry(2.8, 48), 0xdfe6f4, 1)
  const paints = { ground, body: null, door: null, bubble: null, tail: null }
  ground.rotation.x = -Math.PI / 2
  ground.castShadow = false
  scene.add(ground)

  const diorama = new THREE.Group()
  const body = mesh(new THREE.BoxGeometry(1.55, 1.2, 1.25), 0x141824)
  paints.body = body
  body.position.y = 0.66
  diorama.add(body)

  const roof = mesh(new THREE.BoxGeometry(1.78, 0.14, 1.48), 0x5b4dff, 0.48)
  roof.position.y = 1.32
  diorama.add(roof)

  const door = mesh(new THREE.BoxGeometry(0.36, 0.58, 0.08), 0xf4f6ff, 0.4)
  paints.door = door
  door.position.set(0.08, 0.4, 0.64)
  diorama.add(door)

  const awning = mesh(new THREE.BoxGeometry(1.05, 0.07, 0.38), 0x2f6fed, 0.5)
  awning.position.set(0.08, 0.86, 0.78)
  diorama.add(awning)

  const lamp = mesh(new THREE.SphereGeometry(0.16, 24, 16), 0xb7c4ff, 0.28)
  lamp.position.set(-0.95, 0.2, 0.55)
  diorama.add(lamp)

  const bubble = mesh(new THREE.SphereGeometry(0.34, 28, 18), 0xfbfcff, 0.32)
  paints.bubble = bubble
  bubble.position.set(1.05, 1.78, 0.15)
  diorama.add(bubble)
  const tail = mesh(new THREE.BoxGeometry(0.12, 0.12, 0.12), 0xfbfcff, 0.32)
  paints.tail = tail
  tail.position.set(0.82, 1.5, 0.22)
  diorama.add(tail)

  scene.add(diorama)

  const fit = () => {
    const width = el.clientWidth || 320
    const height = el.clientHeight || 420
    const aspect = width / height
    camera.left = -frustum * aspect
    camera.right = frustum * aspect
    camera.top = frustum
    camera.bottom = -frustum
    camera.updateProjectionMatrix()
    renderer.setSize(width, height, false)
  }
  fit()

  const looks = {
    light: { ambient: 0xf4f6ff, ground: 0xdfe6f4, body: 0x141824, door: 0xf4f6ff, bubble: 0xfbfcff },
    dark: { ambient: 0x8ea0c8, ground: 0x1a2030, body: 0x2c3348, door: 0xf4f6ff, bubble: 0xe7ebff },
  }
  const paint = () => {
    const look = looks[document.documentElement.dataset.theme === "dark" ? "dark" : "light"]
    ambient.color.setHex(look.ambient)
    paints.ground.material.color.setHex(look.ground)
    paints.body.material.color.setHex(look.body)
    paints.door.material.color.setHex(look.door)
    paints.bubble.material.color.setHex(look.bubble)
    paints.tail.material.color.setHex(look.bubble)
  }
  paint()
  const themeObserver = new MutationObserver(paint)
  themeObserver.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] })

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches
  let frame = 0
  const clock = new THREE.Clock()
  const tick = () => {
    frame = requestAnimationFrame(tick)
    if (!reduced) {
      const t = clock.getElapsedTime()
      diorama.position.y = Math.sin(t * 1.1) * 0.05
      diorama.rotation.y = Math.sin(t * 0.28) * 0.16
    }
    renderer.render(scene, camera)
  }
  tick()

  const onResize = () => fit()
  window.addEventListener("resize", onResize)

  stop = () => {
    cancelAnimationFrame(frame)
    window.removeEventListener("resize", onResize)
    themeObserver.disconnect()
    scene.traverse((node) => {
      if (!node.isMesh) return
      node.geometry.dispose()
      node.material.dispose()
    })
    renderer.dispose()
    renderer.domElement.remove()
  }
})

onBeforeUnmount(() => stop())
</script>

<template>
  <div ref="host" class="iso" role="img" aria-label="دیورامای ایزومتریک یک پیشخوان کوچک با حباب گفتگو" />
</template>

<style scoped>
.iso {
  position: relative;
  height: 280px;
}

.iso :deep(canvas) {
  width: 100%;
  height: 100%;
  display: block;
}
</style>
