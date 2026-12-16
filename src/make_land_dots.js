// Makes src/land-dots.json, the dotted land behind the map on the home page. Needed only to change the map area.
// Run from an empty folder: npm i world-atlas@2 topojson-client@3 && node <repo>/src/make_land_dots.js <repo>/src/land-dots.json
const { createRequire } = require('module');
const fs = require('fs');

const load = createRequire(process.cwd() + '/');
const world = load('world-atlas/land-50m.json');
const { features } = load('topojson-client').feature(world, world.objects.land);

const AREA = { west: -106, east: 44, north: 70, south: 22 };
const STEP = 1.5; // degrees between dots

const toY = (lat) => (Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360)) * 180) / Math.PI;
const toLat = (y) => (Math.atan(Math.exp((y * Math.PI) / 180)) * 360) / Math.PI - 90;

const polygons = features.flatMap(({ geometry: { type, coordinates } }) => (type === 'Polygon' ? [coordinates] : coordinates));
const inRing = (x, y, ring) => {
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [ax, ay] = ring[i];
    const [bx, by] = ring[j];
    if (ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax) inside = !inside;
  }
  return inside;
};
const isLand = (lon, lat) => polygons.some(([outer, ...lakes]) => inRing(lon, lat, outer) && !lakes.some((lake) => inRing(lon, lat, lake)));

// Each run is [column, row, dots]: neighbouring dots are drawn as one dashed line, which keeps the page small.
const runs = [];
const top = toY(AREA.north);
for (let row = 0; top - (row + 0.5) * STEP > toY(AREA.south); row++) {
  let run = null;
  for (let column = 0; (column + 0.5) * STEP < AREA.east - AREA.west; column++) {
    const land = isLand(AREA.west + (column + 0.5) * STEP, toLat(top - (row + 0.5) * STEP));
    if (land && run) run[2]++;
    else if (land) runs.push((run = [column, row, 1]));
    else run = null;
  }
}
fs.writeFileSync(process.argv[2], JSON.stringify({ area: AREA, step: STEP, runs }) + '\n');
console.log(`${runs.length} runs, ${runs.reduce((sum, run) => sum + run[2], 0)} dots`);
