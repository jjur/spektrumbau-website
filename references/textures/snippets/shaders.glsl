// Procedural texture building blocks (GLSL ES 1.00). Sources: The Book of Shaders ch. 13 (fBm),
// Inigo Quilez "Gradient noise derivatives". Use for BACKGROUNDS and transitions only, not to depict
// a specific product (see textures.md, section 3).

// --- hash / value noise ---------------------------------------------------
float hash21(vec2 p) {
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

float valueNoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);          // smoothstep interpolant
  float a = hash21(i);
  float b = hash21(i + vec2(1.0, 0.0));
  float c = hash21(i + vec2(0.0, 1.0));
  float d = hash21(i + vec2(1.0, 1.0));
  return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}

// --- fBm: octaves with lacunarity 2, gain 0.5 -------------------------------
float fbm(vec2 p) {
  float v = 0.0, amp = 0.5;
  for (int i = 0; i < 5; i++) {
    v += amp * valueNoise(p);
    p = p * 2.02 + vec2(17.3, 9.1);          // offset avoids axis-aligned artefacts
    amp *= 0.5;
  }
  return v;
}

// --- simplex-style 2D noise (Ashima/McEwan, public domain) -----------------
vec3 mod289(vec3 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec2 mod289(vec2 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec3 permute(vec3 x) { return mod289(((x * 34.0) + 1.0) * x); }

float snoise(vec2 v) {
  const vec4 C = vec4(0.211324865405187, 0.366025403784439,
                     -0.577350269189626, 0.024390243902439);
  vec2 i  = floor(v + dot(v, C.yy));
  vec2 x0 = v - i + dot(i, C.xx);
  vec2 i1 = (x0.x > x0.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0);
  vec4 x12 = x0.xyxy + C.xxzz;
  x12.xy -= i1;
  i = mod289(i);
  vec3 p = permute(permute(i.y + vec3(0.0, i1.y, 1.0)) + i.x + vec3(0.0, i1.x, 1.0));
  vec3 m = max(0.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.0);
  m = m * m; m = m * m;
  vec3 x = 2.0 * fract(p * C.www) - 1.0;
  vec3 h = abs(x) - 0.5;
  vec3 ox = floor(x + 0.5);
  vec3 a0 = x - ox;
  m *= 1.79284291400159 - 0.85373472095314 * (a0 * a0 + h * h);
  vec3 g;
  g.x  = a0.x * x0.x + h.x * x0.y;
  g.yz = a0.yz * x12.xz + h.yz * x12.yw;
  return 130.0 * dot(m, g);
}

// --- material "impressions" ------------------------------------------------
// Wood-ish: rings = sin of (coordinate across the board + fbm warp), grain stretched along the board.
float wood(vec2 uv) {
  vec2 p = uv * vec2(1.0, 6.0);
  float warp = fbm(p * 1.5) * 2.0;
  float rings = sin((p.x * 18.0 + warp) * 3.14159);
  return 0.5 + 0.5 * rings * 0.6 + (fbm(p * 12.0) - 0.5) * 0.15;
}

// Marble-ish veins: turbulence = sum of abs(noise)
float turbulence(vec2 p) {
  float v = 0.0, amp = 0.5;
  for (int i = 0; i < 5; i++) { v += amp * abs(snoise(p)); p *= 2.0; amp *= 0.5; }
  return v;
}
float marble(vec2 uv) {
  return 0.5 + 0.5 * sin(uv.x * 6.0 + turbulence(uv * 3.0) * 6.0);
}

// Brushed metal: high-frequency noise stretched along one axis
float brushed(vec2 uv) {
  return fbm(uv * vec2(400.0, 3.0));
}
