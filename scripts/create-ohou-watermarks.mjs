#!/usr/bin/env node

import { mkdir } from "node:fs/promises";
import { existsSync } from "node:fs";
import { dirname, join, parse } from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "../frontend/node_modules/.pnpm/sharp@0.34.5/node_modules/sharp/lib/index.js";

// 오늘의집 업로드용 사본을 만드는 도구입니다.
// 원본 사진은 수정하지 않으며, 새 JPEG에는 EXIF/GPS 정보를 포함하지 않습니다.

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const photosRoot = join(root, "frontend/public/cases/projects-assets");
const outputRoot = join(root, "output/ohou-watermarked");

// 내부 '오늘의집 첫 등록 3건' 초안의 A컷 순서와 일치합니다.
const sets = [
  {
    folder: "01-ansan-ipark",
    files: [
      "case01-01-kitchen.jpg", "case01-02-living.jpg", "case01-03-entry.jpg",
      "case01-06-dining.jpg", "case01-05-bath.jpg", "case01-10-living2.jpg"
    ]
  },
  {
    folder: "02-daeyami-ipark",
    files: [
      "case02-02-living2.jpg", "case02-before-living.jpg", "case02-01-living.jpg",
      "case02-03-kitchen.jpg", "case02-before-bath.jpg", "case02-04-bath.jpg",
      "case02-05-hall.jpg", "case02-09-bath2.jpg"
    ]
  },
  {
    folder: "03-ansan-samik-1",
    files: [
      "case03-01-living.jpg", "case03-06-living2.jpg", "case03-05-door.jpg",
      "case03-07-hall.jpg", "case03-03-bath.jpg", "case03-02-kitchen.jpg"
    ]
  }
];

function escapeXml(value) {
  return String(value).replace(/[&<>'"]/g, char => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&apos;", "\"": "&quot;" })[char]);
}

function watermarkSvg(width, height) {
  const edge = Math.max(width, height);
  // 사진 중앙에 작고 은은하게 놓는 방식입니다. 사진의 가로·세로 방향과 관계없이
  // 같은 비율로 보이도록 가장 긴 변을 기준으로 계산합니다.
  const logoSize = Math.max(46, Math.round(edge * 0.043));
  const nameSize = Math.max(19, Math.round(edge * 0.018));
  const phraseSize = Math.max(12, Math.round(edge * 0.0105));
  const gap = Math.round(logoSize * 0.27);
  const textWidth = Math.max(Math.round(nameSize * 4.5), Math.round(phraseSize * 10.5));
  const groupWidth = logoSize + gap + textWidth;
  const groupHeight = Math.round(logoSize * 1.08);
  const x = Math.round((width - groupWidth) / 2);
  const y = Math.round((height - groupHeight) / 2);
  const logoX = x;
  const logoY = y;
  const textX = logoX + logoSize + gap;
  const nameY = y + Math.round(logoSize * 0.46);
  const phraseY = y + Math.round(logoSize * 0.90);

  return Buffer.from(`
    <svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">
      <g opacity="0.54">
      <g transform="translate(${logoX} ${logoY}) scale(${logoSize / 100})" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 32V12h20M88 68v20H68"/>
        <path d="M52 29V58C52 66 48 71 42 69"/>
        <circle cx="72" cy="24" r="7" fill="#ffffff" stroke="none"/>
      </g>
      <text x="${textX}" y="${nameY}" fill="#ffffff" font-family="Apple SD Gothic Neo, AppleGothic, sans-serif" font-size="${nameSize}" font-weight="700" letter-spacing="-1">${escapeXml("조은 디자인")}</text>
      <text x="${textX}" y="${phraseY}" fill="#ffffff" font-family="Apple SD Gothic Neo, AppleGothic, sans-serif" font-size="${phraseSize}" font-weight="600">${escapeXml("좋은 공간, 조은 디자인")}</text>
      </g>
    </svg>
  `);
}

let created = 0;
for (const set of sets) {
  const destination = join(outputRoot, set.folder);
  await mkdir(destination, { recursive: true });
  for (const file of set.files) {
    const source = join(photosRoot, file);
    if (!existsSync(source)) throw new Error(`원본을 찾을 수 없습니다: ${file}`);
    const image = sharp(source, { failOn: "error" }).rotate();
    const { width, height } = await image.metadata();
    if (!width || !height) throw new Error(`크기를 읽을 수 없습니다: ${file}`);
    const output = join(destination, `${parse(file).name}.jpg`);
    await image
      .composite([{ input: watermarkSvg(width, height), top: 0, left: 0 }])
      .jpeg({ quality: 94, chromaSubsampling: "4:4:4", mozjpeg: true })
      .toFile(output);
    created += 1;
  }
}

console.log(`오늘의집 업로드용 워터마크 사진 ${created}장을 만들었습니다: ${outputRoot}`);
