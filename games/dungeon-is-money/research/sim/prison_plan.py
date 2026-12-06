"""지하감옥(17 문서)의 방 평면도와 배치 시험.

python prison_plan.py          방 검사, 배치 시험, 그림 두 장(art/prison-rooms.svg, art/prison-map.svg)
단위는 m. 방 안쪽은 칸 14m에서 벽 0.8m를 뺀 크기다. 출입구는 칸 변의 가운데에만 난다(게임의 모듈 규격).
"""
import random
import sys
from collections import Counter, deque
from pathlib import Path

ART = Path(__file__).resolve().parents[2] / "art"
CELL, WALL = 14.0, 0.8
# 종류: F 여는 가구, P 미는 것, H 숨는 곳, D 장치, T 고정물, G 보물 자리, S 해골, K 모자걸이, B 창살(선)
N = "normal"


def cell_block():
    out = []
    for y0, y1, bar in ((0.2, 3.2, 3.3), (10.0, 13.0, 9.9)):
        for xs in ((0.2, 2.65), (8.1, 10.8, 13.5, 16.2), (22.1, 24.55)):
            for i, x in enumerate(xs):
                w = 2.5 if len(xs) == 4 else 2.25
                out += [("H", x + 0.1, y0 + (0.1 if y0 < 5 else 2.1), 1.9, 0.8, ""), ("B", x, bar, w, 0, "")]
                for side in (x - 0.1, x + w + 0.1):
                    out.append(("B", side, y0, 0, 3.0, ""))
    out += [("S", 4.4, 2.2), ("S", 12.4, 2.2), ("S", 23.2, 2.2), ("S", 9.4, 10.9), ("S", 17.4, 10.9), ("S", 25.8, 10.9),
            ("G", 14.8, 2.2), ("G", 1.3, 10.9), ("G", 14.8, 10.9), ("G", 25.8, 2.2),
            ("D", 12.9, 6.0, 1.4, 1.2, "레버"), ("P", 8.4, 5.2, 2.6, 1.1, "수레"), ("F", 16.2, 6.9, 2.4, 1.0, "책상"),
            ("T", 2.6, 4.4, 3.6, 1.1, "계단"), ("P", 3.4, 7.7, 0.9, 0.9, ""), ("P", 10.2, 7.7, 0.9, 0.9, ""),
            ("P", 22.6, 4.6, 0.9, 0.9, ""), ("P", 22.4, 7.6, 2.2, 0.6, "의자"), ("S", 19.2, 5.2)]
    return out


def yard():
    out = [("D", 12.2, 12.2, 2.8, 2.8, "형틀"), ("T", 1.2, 1.2, 3.6, 3.6, "감시탑"), ("S", 5.4, 5.4)]
    import math
    for i in range(8):
        a = math.pi / 4 * i + 0.39
        out.append(("S", round(13.6 + 5.4 * math.cos(a), 1), round(13.6 + 5.4 * math.sin(a), 1)))
    out += [("T", 9.0, 2.4, 0.5, 4.2, "담"), ("T", 17.6, 2.4, 0.5, 4.2, ""), ("T", 9.0, 20.6, 0.5, 4.2, ""),
            ("T", 17.6, 20.6, 0.5, 4.2, "담"), ("T", 2.4, 13.2, 4.0, 0.5, ""), ("T", 20.8, 13.2, 4.0, 0.5, ""),
            ("P", 11.2, 2.2, 4.4, 0.8, "긴 의자"), ("P", 11.2, 24.2, 4.4, 0.8, "긴 의자"), ("P", 11.8, 4.8, 1.1, 1.1, "쇠공"),
            ("P", 14.4, 20.8, 1.1, 1.1, "쇠공"), ("P", 21.0, 2.0, 2.6, 1.2, "수레"), ("G", 24.9, 4.4),
            ("F", 24.4, 1.0, 1.8, 1.0, "궤짝"), ("P", 20.8, 4.6, 3.0, 0.5, "빨랫줄"), ("T", 2.0, 22.0, 3.6, 2.6, "돌무더기"),
            ("G", 4.8, 20.6), ("F", 6.2, 24.9, 1.6, 1.0, "연장함"), ("P", 21.4, 22.4, 1.2, 1.2, "통"),
            ("P", 23.0, 23.0, 1.2, 1.2, "통"), ("H", 23.4, 20.4, 1.8, 1.2, "건초"), ("F", 24.6, 24.6, 1.6, 1.0, ""),
            ("P", 1.2, 10.0, 0.8, 2.8, ""), ("P", 25.2, 15.0, 0.8, 2.8, ""), ("F", 1.2, 15.2, 1.0, 2.2, "장작"),
            ("P", 3.4, 8.2, 2.6, 0.7, "의자"), ("P", 21.2, 8.6, 2.6, 0.7, "의자"), ("P", 3.2, 17.8, 2.6, 0.7, ""),
            ("P", 21.2, 17.4, 2.6, 0.7, "")]
    return out


# id: (이름, 칸 가로, 칸 세로, 천장 m, 늘 나옴, 배치)
ROOMS = {
    "gate": ("정문", 1, 1, 4.5, True, [
        ("D", 4.2, 4.0, 4.8, 1.0, "접수대"), ("F", 0.2, 0.2, 2.2, 0.7, "서랍"), ("F", 2.6, 0.2, 2.0, 0.7, ""),
        ("F", 8.8, 0.2, 4.2, 0.7, "무기 선반"), ("K", 0.1, 1.6, 0.4, 2.2, ""), ("G", 3.4, 1.2), ("S", 6.6, 3.2),
        ("P", 0.2, 8.6, 0.7, 3.8, ""), ("P", 12.3, 8.6, 0.7, 3.8, "선반"), ("P", 2.2, 8.0, 2.4, 0.6, "의자"),
        ("P", 8.6, 8.0, 2.4, 0.6, "의자"), ("F", 11.6, 1.8, 1.3, 0.9, "궤짝"), ("T", 3.6, 10.4, 0.8, 0.8, ""),
        ("T", 8.8, 10.4, 0.8, 0.8, ""), ("P", 1.6, 11.8, 1.0, 1.0, "통"), ("P", 10.6, 11.8, 1.0, 1.0, "통"),
        ("B", 5.1, 11.5, 3.0, 0, "쇠창살문"), ("P", 10.4, 4.0, 0.8, 1.6, ""), ("P", 2.2, 3.4, 0.8, 1.4, "")]),
    "yard": ("운동장", 2, 2, 9.0, True, yard()),
    "cells": ("감방 복도", 2, 1, 8.0, True, cell_block()),
    "vault": ("금고방", 1, 1, 6.0, True, [
        ("T", 0.2, 0.2, 5.0, 3.8, ""), ("T", 8.0, 0.2, 5.0, 3.8, ""), ("D", 0.8, 4.0, 4.0, 0.7, "금고 문"), ("G", 2.7, 2.0),
        ("S", 5.8, 4.4), ("S", 8.2, 5.4), ("F", 9.2, 4.2, 3.6, 0.8, "장부장"), ("D", 3.8, 7.6, 4.8, 1.0, "계산대"),
        ("P", 4.6, 9.4, 0.7, 0.7, ""), ("P", 7.0, 9.4, 0.7, 0.7, ""), ("F", 0.2, 9.0, 0.7, 3.6, ""), ("F", 12.3, 8.6, 0.7, 4.0, "금고함"),
        ("G", 11.6, 9.6), ("P", 10.0, 11.2, 1.0, 1.0, "저울"), ("P", 1.9, 10.4, 1.8, 1.4, "자루"), ("P", 10.2, 7.8, 0.8, 1.6, "")]),
    "warden": ("소장실", 1, 1, 6.0, True, [
        ("D", 3.4, 3.0, 6.4, 2.4, "거인 책상"), ("P", 5.4, 1.5, 2.2, 1.2, "의자"), ("H", 0.2, 8.4, 3.0, 4.6, "거인 침대"),
        ("H", 10.4, 8.4, 2.6, 4.4, "거인 옷장"), ("F", 0.2, 0.2, 4.6, 1.0, "거인 서랍"), ("F", 8.8, 0.2, 4.2, 1.0, "책장"),
        ("G", 2.4, 1.7), ("G", 9.8, 10.2), ("K", 12.7, 1.8, 0.4, 2.2, ""), ("P", 4.4, 8.0, 1.4, 1.4, "촛대"),
        ("P", 8.0, 8.0, 1.2, 1.2, "장화"), ("F", 3.8, 10.6, 1.2, 1.8, ""), ("P", 8.4, 10.8, 1.0, 1.0, "지구본"), ("P", 0.4, 2.2, 1.2, 2.0, "")]),
    "solitary": ("독방 골목", 1, 1, 3.8, False, [
        ("T", 0.2, 0.2, 4.4, 0.4, ""), ("B", 2.2, 0.7, 0, 3.4, ""), ("B", 0.2, 4.1, 4.4, 0, ""), ("B", 4.7, 0.7, 0, 3.4, ""),
        ("H", 0.3, 0.8, 1.7, 0.8, ""), ("H", 2.5, 0.8, 1.7, 0.8, ""), ("B", 8.5, 0.2, 0, 3.9, ""), ("B", 8.5, 4.1, 4.5, 0, ""),
        ("H", 8.9, 0.4, 1.8, 0.8, ""), ("B", 10.9, 0.2, 0, 3.9, ""), ("H", 11.1, 0.4, 1.8, 0.8, ""),
        ("B", 0.2, 9.1, 4.5, 0, ""), ("B", 4.7, 9.1, 0, 3.9, ""), ("B", 2.4, 9.1, 0, 3.9, ""), ("H", 0.3, 12.0, 1.8, 0.8, ""),
        ("H", 2.7, 12.0, 1.8, 0.8, ""), ("B", 8.5, 9.1, 4.5, 0, ""), ("B", 8.5, 9.1, 0, 3.9, ""), ("B", 10.9, 9.1, 0, 3.9, ""),
        ("H", 8.8, 12.0, 1.8, 0.8, ""), ("H", 11.1, 12.0, 1.8, 0.8, ""), ("G", 3.4, 2.8), ("S", 1.2, 2.8), ("S", 12.0, 2.8),
        ("S", 3.6, 10.4), ("G", 9.7, 10.4), ("D", 5.6, 5.7, 2.0, 1.7, "쇠공 틀"), ("P", 3.0, 5.0, 0.9, 0.9, ""), ("P", 9.4, 7.2, 0.9, 0.9, "쇠공")]),
    "guardroom": ("간수 휴게실", 1, 1, 3.8, False, [
        ("D", 5.4, 5.4, 2.4, 2.4, "카드판"), ("S", 6.6, 4.8), ("S", 6.6, 8.4), ("S", 4.8, 6.6), ("S", 8.4, 6.6),
        *[("F", 0.2 + i * 0.9, 0.2, 0.8, 0.7, "") for i in range(5)], ("G", 3.3, 1.3), ("K", 9.0, 0.1, 3.6, 0.4, "모자걸이"),
        ("P", 0.2, 9.4, 1.1, 3.4, "술통"), ("F", 11.9, 1.8, 1.1, 2.6, "찬장"), ("H", 10.0, 10.6, 2.8, 1.8, "긴 침상"),
        ("P", 2.2, 2.6, 2.0, 0.9, "탁자"), ("P", 9.2, 3.0, 1.2, 1.2, ""), ("P", 2.4, 10.8, 2.2, 1.0, "과녁"), ("F", 8.6, 9.0, 1.0, 1.0, ""),
        ("D", 12.2, 8.6, 0.8, 1.4, "화덕")]),
    "evidence": ("압수품 창고", 1, 1, 5.0, False, [
        *[("D", 1.6 + i * 2.2, 2.0, 0.7, 3.0, "") for i in range(5)], *[("D", 1.6 + i * 2.2, 8.2, 0.7, 3.0, "") for i in range(5)],
        ("G", 2.0, 4.4), ("G", 6.4, 2.7), ("G", 10.8, 9.2), ("F", 0.2, 0.2, 2.6, 1.0, "궤짝"), ("F", 3.2, 0.2, 1.8, 1.0, ""),
        ("F", 9.4, 0.2, 3.4, 1.0, "그림"), ("P", 0.2, 12.0, 3.6, 1.0, "갑옷"), ("P", 9.0, 12.0, 3.8, 1.0, "수레"), ("S", 9.6, 6.6), ("S", 3.4, 6.4)]),
    "mess": ("식당", 2, 1, 5.0, False, [
        ("D", 3.6, 3.2, 9.0, 1.2, "긴 식탁"), ("D", 3.6, 8.8, 9.0, 1.2, "긴 식탁"), ("D", 15.8, 3.2, 8.0, 1.2, "긴 식탁"),
        ("D", 15.8, 8.8, 8.0, 1.2, "긴 식탁"), *[("S", x, y) for x, y in ((5, 2.6), (8, 2.6), (11, 5.0), (6, 10.6), (9.6, 8.2), (17, 5), (20, 2.4), (18.4, 10.6), (22, 8.2))],
        *[("P", x, y, w, 0.5, "") for y in (1.9, 5.1, 7.5, 10.7) for x, w in ((4.2, 1.2), (6.0, 1.4), (8.6, 1.4), (16.6, 2.0), (21.4, 1.6))
          if not (y == 1.9 and x == 6.0)],
        ("D", 13.4, 5.8, 1.6, 1.6, "종"), ("F", 0.2, 0.2, 3.2, 0.9, "찬장"), ("F", 9.0, 0.2, 3.6, 0.9, "찬장"), ("P", 23.8, 11.6, 2.8, 1.2, "수레"),
        ("P", 0.2, 10.6, 1.2, 2.2, "통"), ("G", 10.8, 1.4), ("G", 24.6, 1.2), ("F", 23.4, 0.2, 3.4, 0.7, "그릇장"), ("F", 9.2, 12.2, 3.6, 0.8, "")]),
    "kitchen": ("부엌", 1, 1, 4.5, False, [
        ("D", 5.4, 5.4, 2.4, 2.4, "큰 솥"), ("P", 1.8, 2.4, 2.8, 1.2, "조리대"), ("P", 8.8, 2.4, 2.8, 1.2, "조리대"),
        ("P", 1.8, 9.4, 2.8, 1.2, "도마"), ("F", 0.2, 0.2, 4.6, 0.8, "찬장"), ("F", 8.6, 0.2, 4.4, 0.8, "냄비걸이"),
        ("H", 10.6, 10.6, 2.2, 2.2, "큰 독"), ("F", 0.2, 11.6, 3.8, 1.0, "곡식통"), ("G", 2.8, 1.4), ("S", 4.8, 6.4), ("S", 9.0, 8.8),
        ("P", 8.8, 10.8, 1.2, 1.2, "통"), ("D", 12.0, 2.2, 1.0, 2.6, "아궁이"), ("G", 9.6, 9.9)]),
    "infirmary": ("의무실", 1, 1, 3.8, False, [
        *[("H", x, y, 2.4, 1.1, "") for x in (0.4, 10.4) for y in (0.8, 3.2, 9.0, 11.4)],
        *[("B", x, y, 0, 1.7, "") for x in (3.3, 9.9) for y in (0.5, 2.9, 8.7, 11.1)],
        ("S", 1.6, 1.4), ("S", 11.6, 3.8), ("S", 1.6, 12.0), ("G", 11.6, 1.4), ("G", 1.6, 9.6), ("F", 3.8, 0.2, 1.4, 0.8, "약장"),
        ("D", 5.5, 5.8, 2.2, 1.4, "수술대"), ("P", 4.6, 2.6, 0.9, 0.9, ""), ("P", 7.8, 3.4, 1.2, 0.8, ""), ("P", 4.4, 9.4, 1.2, 0.9, "목발"), ("P", 8.0, 9.8, 0.9, 0.9, "")]),
    "chapel": ("예배당", 1, 1, 8.0, False, [
        ("T", 2.6, 1.5, 2.0, 0.5, ""), ("D", 8.6, 0.4, 3.0, 1.2, "헌금함"), ("G", 10.1, 2.0), ("F", 0.3, 0.3, 2.0, 1.0, "촛대장"),
        *[("P", x, y, 3.4, 0.7, "") for x in (1.6, 8.2) for y in (3.6, 8.2, 10.2)],
        *[("S", x, y) for x, y in ((2.4, 4.8), (4.2, 4.8), (9.2, 4.8), (2.8, 9.4), (10.6, 9.4), (9.0, 11.4))],
        ("H", 0.2, 11.8, 2.2, 1.2, "고해실"), ("D", 10.8, 11.8, 2.0, 1.2, "오르간"), ("P", 6.1, 6.0, 1.0, 1.0, "향로")]),
    "pit": ("우물 감옥", 1, 1, 7.0, False, [
        ("D", 3.4, 3.4, 6.4, 6.4, "구덩이"), ("D", 10.6, 1.6, 1.8, 1.4, "도르래"), ("G", 6.6, 8.6), ("S", 4.6, 4.6), ("S", 11.4, 10.6),
        ("F", 0.2, 0.2, 3.6, 0.9, "밧줄장"), ("P", 0.4, 10.8, 1.8, 1.8, "쇠우리"), ("P", 2.6, 11.2, 1.0, 1.0, ""), ("P", 9.2, 11.6, 1.4, 1.0, "쇠공"),
        ("F", 11.8, 11.8, 1.2, 1.1, ""), ("P", 1.2, 2.0, 1.2, 1.2, "통"), ("F", 9.0, 0.2, 3.0, 0.8, "사슬")]),
    "bath": ("목욕장", 2, 1, 6.0, False, [
        ("D", 8.4, 3.6, 9.8, 5.6, "큰 탕"), ("G", 12.0, 5.0), ("G", 16.0, 8.0), ("P", 2.2, 3.4, 1.2, 1.2, "비누통"), ("P", 22.0, 9.0, 1.2, 1.2, "비누통"),
        ("F", 0.2, 0.2, 4.4, 0.8, "옷장"), ("F", 9.0, 0.2, 5.0, 0.8, "바구니"), ("F", 22.4, 0.2, 4.4, 0.8, "옷장"), ("H", 0.4, 10.0, 2.6, 2.6, "빨래 더미"),
        ("P", 9.0, 11.4, 3.4, 0.7, "의자"), ("P", 14.4, 11.4, 3.4, 0.7, "의자"), ("P", 23.6, 3.0, 0.7, 2.2, ""), ("S", 5.0, 9.6), ("S", 19.6, 3.2), ("S", 11.0, 10.4),
        ("T", 5.2, 3.4, 0.9, 0.9, ""), ("T", 20.8, 5.8, 0.9, 0.9, ""), ("P", 24.2, 11.6, 2.2, 1.0, "물통"), ("P", 4.0, 7.2, 1.2, 0.8, ""), ("F", 15.4, 0.2, 3.2, 0.8, ""),
        ("P", 23.0, 7.4, 0.9, 0.9, "")]),
    "laundry": ("세탁실", 1, 1, 4.5, False, [
        *[("P", x, y, 4.0, 0.3, "") for x, y in ((1.0, 3.0), (8.0, 3.0), (2.4, 4.6), (7.6, 8.8), (1.4, 9.0), (8.2, 10.4))],
        ("D", 11.2, 11.4, 1.7, 1.6, "빨래 구멍"), ("P", 5.6, 5.8, 2.0, 1.6, "빨래통"), ("H", 0.2, 10.6, 2.8, 2.2, "빨래 더미"), ("F", 0.2, 0.2, 4.2, 0.8, "바구니"),
        ("F", 9.0, 0.2, 3.8, 0.8, "다리미"), ("G", 4.0, 1.5), ("G", 3.6, 11.2), ("S", 9.6, 4.6), ("S", 3.2, 6.4), ("P", 8.6, 12.0, 1.4, 0.9, "수레")]),
    "forge": ("족쇄 대장간", 1, 1, 5.0, False, [
        ("D", 0.2, 0.2, 3.4, 2.6, "화덕"), ("P", 4.4, 3.6, 1.4, 1.0, "모루"), ("P", 7.8, 4.2, 1.4, 1.0, "모루"), ("F", 8.6, 0.2, 4.2, 0.8, "망치 걸이"),
        ("P", 1.6, 9.4, 3.2, 1.2, "작업대"), ("P", 8.6, 9.2, 3.2, 1.2, "작업대"), ("F", 0.2, 11.8, 3.6, 1.0, "족쇄함"), ("H", 10.6, 11.4, 2.2, 1.4, "석탄함"),
        ("P", 5.8, 6.4, 1.6, 1.6, "물통"), ("S", 6.2, 4.8), ("S", 10.0, 8.4), ("G", 2.4, 11.2), ("P", 11.6, 2.4, 1.0, 1.0, "쇠공"), ("P", 10.0, 2.6, 1.0, 1.0, ""), ("G", 11.2, 1.6)]),
    "ossuary": ("납골당", 1, 2, 4.5, False, [
        *[("D", 4.2, y, 1.4, 2.6, "관") for y in (2.6, 9.0, 15.6, 22.0)], *[("D", 7.8, y, 1.4, 2.6, "관") for y in (3.6, 10.0, 16.6, 22.6)],
        *[("F", 0.2, y, 1.4, 3.6, "뼈 벽감") for y in (0.6, 9.2, 14.6, 23.2)], *[("F", 11.6, y, 1.4, 3.6, "") for y in (0.6, 9.2, 14.6, 23.2)],
        ("H", 5.4, 12.8, 2.4, 1.6, "뼈 더미"), ("G", 5.0, 8.4), ("G", 8.6, 20.0), ("S", 3.2, 6.8), ("S", 10.2, 13.4), ("S", 6.6, 19.4),
        ("P", 2.2, 12.9, 1.0, 1.0, ""), ("P", 9.8, 6.6, 0.8, 0.8, ""), ("P", 2.4, 19.9, 0.9, 0.9, "촛대"), ("P", 10.2, 21.0, 0.9, 0.9, ""), ("P", 6.2, 6.0, 1.0, 1.0, "항아리")]),
    "visiting": ("면회실", 1, 1, 3.8, False, [
        ("B", 3.4, 4.0, 0, 5.2, ""), ("B", 3.4, 4.0, 6.4, 0, "창살"), ("B", 9.8, 4.0, 0, 5.2, ""), ("B", 3.4, 9.2, 6.4, 0, ""),
        ("D", 5.6, 5.8, 2.0, 1.4, "탁자"), ("G", 6.6, 7.8), ("S", 4.6, 5.0), ("S", 8.6, 8.2), ("P", 1.8, 2.6, 2.2, 0.6, "의자"), ("P", 8.8, 2.6, 2.2, 0.6, "의자"),
        ("F", 0.2, 0.2, 4.4, 0.8, "선물장"), ("F", 8.6, 0.2, 4.2, 0.8, ""), ("P", 1.8, 10.4, 2.2, 0.6, ""), ("P", 8.8, 10.4, 2.2, 0.6, ""), ("F", 0.2, 11.9, 3.6, 1.0, "짐장"),
        ("F", 9.4, 11.9, 3.4, 1.0, ""), ("G", 11.8, 1.5), ("P", 11.4, 3.8, 0.8, 0.8, "화분")]),
    "barracks": ("간수 숙소", 1, 1, 3.8, False, [
        *[("H", x, 0.4, 1.3, 2.6, "") for x in (0.4, 2.8, 9.0, 11.4)], *[("H", x, 10.2, 1.3, 2.6, "") for x in (0.4, 2.8, 9.0, 11.4)],
        ("K", 12.7, 8.2, 0.4, 1.8, ""), *[("F", x, 3.4, 1.0, 0.7, "") for x in (0.5, 2.9, 9.2, 11.5)], *[("F", x, 9.2, 1.0, 0.7, "") for x in (0.5, 2.9, 9.2)],
        ("G", 3.4, 4.5), ("S", 1.0, 1.6), ("S", 9.6, 1.6), ("S", 3.4, 11.4), ("S", 12.0, 11.4), ("P", 5.6, 5.6, 2.0, 2.0, "난로"), ("P", 8.6, 5.8, 0.8, 1.4, "장화"), ("P", 3.6, 5.8, 0.9, 1.4, "")]),
}
# 빈 바닥을 메우는 것들. 검사(빈 바닥 4.3m, 운동장 6.6m)가 걸린 자리에 놓았다.
MORE = {
    "gate": [("P", 5.8, 7.4, 1.6, 0.8, "명부대"), ("P", 10.9, 6.2, 0.8, 0.8, "")],
    "yard": [("P", 8.6, 9.6, 1.2, 1.2, "통"), ("P", 8.6, 16.6, 1.4, 1.0, "통"), ("P", 17.4, 9.8, 1.2, 1.2, "모래통"), ("P", 17.2, 16.6, 1.2, 1.2, "통")],
    "cells": [("P", 6.2, 7.4, 1.2, 0.9, "빨래통"), ("P", 19.9, 6.2, 1.0, 1.0, "쇠공")],
    "guardroom": [("P", 2.2, 6.2, 1.2, 1.4, "북"), ("P", 6.0, 2.4, 1.2, 1.0, ""), ("P", 10.2, 6.0, 1.2, 1.2, "통"), ("P", 6.2, 10.4, 1.0, 1.0, "")],
    "mess": [("P", 24.4, 6.1, 1.0, 1.0, "통"), ("P", 1.9, 6.1, 1.0, 1.0, "통")],
    "kitchen": [("P", 2.2, 6.1, 1.1, 1.2, "장작"), ("P", 9.9, 5.6, 1.2, 1.4, "탁자"), ("P", 6.2, 10.3, 1.0, 1.0, "통"), ("P", 6.2, 2.0, 1.0, 0.9, "")],
    "infirmary": [("P", 10.2, 6.2, 1.1, 0.9, "들것"), ("P", 1.9, 6.2, 1.1, 0.9, "대야")],
    "bath": [("P", 5.4, 9.9, 1.4, 1.0, "대야"), ("P", 20.2, 2.6, 1.4, 0.9, "대야"), ("P", 19.4, 10.6, 1.0, 1.0, "통")],
    "laundry": [("P", 9.6, 5.8, 1.4, 1.2, "물통")],
    "forge": [("P", 2.2, 6.0, 1.2, 1.4, "풀무"), ("P", 10.2, 5.8, 1.4, 1.2, "쇳덩이")],
    "ossuary": [("P", 1.9, 6.2, 1.0, 1.0, "항아리")],
    "barracks": [("P", 5.9, 9.4, 1.2, 1.0, "궤짝"), ("P", 5.9, 2.8, 1.2, 1.0, "궤짝")],
}
for _k, _v in MORE.items():
    ROOMS[_k][5].extend(_v)
LINKS = {"door": 0.35, "bars": 0.27, "crack": 0.23, "hatch": 0.15}  # 방과 방 사이
HALL_LINKS = {"door": 0.80, "bars": 0.12, "crack": 0.05, "hatch": 0.03}  # 방과 통로 사이
SIZES = {1: (5, 4), 2: (7, 3), 3: (6, 4), 4: (7, 4)}
HALLS = {1: 5, 2: 5, 3: 6, 4: 7}  # 통로 칸. 통로끼리는 문 없이 트여 있다


def is_hall(k):
    return k.startswith("hall")


def label(k):
    return "통로" if is_hall(k) else ROOMS[k][0]


def size(r):
    return r[1] * CELL - WALL, r[2] * CELL - WALL


def mids(r):
    w, h = size(r)
    out = []
    for i in range(r[1]):
        x = i * CELL + (CELL - WALL) / 2
        out += [(x, 0), (x, h)]
    for j in range(r[2]):
        y = j * CELL + (CELL - WALL) / 2
        out += [(0, y), (w, y)]
    return out


def check_room(rid, r):
    """넘침, 겹침, 문 앞 자리, 문끼리 걸어서 이어짐, 가장 넓은 빈 바닥."""
    w, h = size(r)
    solid = [it for it in r[5] if it[0] in "FPHDTK" and len(it) > 4]
    bad = []
    for it in solid:
        if it[1] < 0 or it[2] < 0 or it[1] + it[3] > w + 1e-6 or it[2] + it[4] > h + 1e-6:
            bad.append(("밖으로", it))
    for i, a in enumerate(solid):
        for b in solid[i + 1:]:
            if min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]) > 0.01 and min(a[2] + a[4], b[2] + b[4]) - max(a[2], b[2]) > 0.01:
                bad.append(("겹침", a, b))
    bars = [it for it in r[5] if it[0] == "B"]
    for mx, my in mids(r):
        x0, x1 = (mx - 1.3, mx + 1.3) if my in (0, h) else ((0, 1.3) if mx == 0 else (w - 1.3, w))
        y0, y1 = (my - 1.3, my + 1.3) if mx in (0, w) and my not in (0, h) else ((0, 1.3) if my == 0 else (h - 1.3, h))
        for it in solid + bars:
            if it[0] == "B" and it[5] == "쇠창살문":
                continue
            if min(it[1] + it[3], x1) - max(it[1], x0) > 0.01 and min(it[2] + max(it[4], .05), y1) - max(it[2], y0) > 0.01:
                bad.append(("문 앞 막힘", (mx, my), it))
    q = 0.2
    nx, ny = int(w / q), int(h / q)

    def dist(px, py):
        d = min(px, py, w - px, h - py)
        for it in solid + bars:
            if it[0] == "B" and it[5] == "쇠창살문":
                continue
            dx = max(it[1] - px, 0, px - it[1] - it[3])
            dy = max(it[2] - py, 0, py - it[2] - it[4])
            d = min(d, (dx * dx + dy * dy) ** 0.5)
        return d
    grid = [[dist((i + .5) * q, (j + .5) * q) for j in range(ny)] for i in range(nx)]
    empty = max(max(c) for c in grid) * 2
    ok = [[grid[i][j] >= 0.35 for j in range(ny)] for i in range(nx)]
    pts = []
    for mx, my in mids(r):
        pts.append((min(nx - 1, int(min(max(mx, .5), w - .5) / q)), min(ny - 1, int(min(max(my, .5), h - .5) / q))))
    seen, dq = {pts[0]}, deque([pts[0]])
    while dq:
        i, j = dq.popleft()
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < nx and 0 <= b < ny and ok[a][b] and (a, b) not in seen:
                seen.add((a, b))
                dq.append((a, b))
    for p, m in zip(pts, mids(r)):
        if p not in seen:
            bad.append(("문까지 못 감", m))
    cnt = Counter(it[0] for it in r[5])
    return bad, empty, cnt


def pack(players, rng):
    """직사각형 격자를 방으로 빈칸 없이 채운다. 실패하면 None."""
    W, H = SIZES[players]
    fixed = [k for k, r in ROOMS.items() if r[4]]
    left = W * H - HALLS[players] - sum(ROOMS[k][1] * ROOMS[k][2] for k in fixed)
    pool = [k for k, r in ROOMS.items() if not r[4]]
    rng.shuffle(pool)
    chosen = []
    for k in pool:
        n = ROOMS[k][1] * ROOMS[k][2]
        if n <= left:
            chosen.append(k)
            left -= n
    if left:
        return None
    if "kitchen" in chosen and "mess" not in chosen and rng.random() < 0.5:
        return None
    order = sorted(fixed + chosen, key=lambda k: -ROOMS[k][1] * ROOMS[k][2])
    grid, place = {}, {}
    big = [k for k in order if ROOMS[k][1] * ROOMS[k][2] > 1]
    for k in big:
        w, h = ROOMS[k][1:3]
        opts = []
        for ww, hh in {(w, h), (h, w)}:
            for x in range(W - ww + 1):
                for y in range(H - hh + 1):
                    cs = [(x + i, y + j) for i in range(ww) for j in range(hh)]
                    if not any(c in grid for c in cs):
                        opts.append((x, y, ww, hh, cs))
        if not opts:
            return None
        x, y, ww, hh, cs = rng.choice(opts)
        place[k] = (x, y, ww, hh)
        for c in cs:
            grid[c] = k
    ones = [k for k in order if k not in big]
    free = [(x, y) for x in range(W) for y in range(H) if (x, y) not in grid]
    rng.shuffle(free)
    near = lambda c: [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
    edge = [c for c in free if c[1] == H - 1 and any(n in free for n in near(c))]  # 입구는 아래쪽 변
    if not edge:
        return None
    g = rng.choice(edge)
    free.remove(g)
    ones.remove("gate")
    place["gate"], grid[g] = (*g, 1, 1), "gate"
    # 통로: 정문 옆에서 자라는 한 덩어리. 2x2로 뭉치지 않고, 아직 통로에 닿지 않은 칸을 많이 만나는 쪽으로 간다
    halls = []
    served = set()
    while len(halls) < HALLS[players]:
        opts = []
        for c in free:
            if not any(n in halls for n in near(c)) and (halls or g not in near(c)):
                continue
            if any(all((c[0] + i, c[1] + j) in halls or (i, j) == (0, 0) for i in (0, sx) for j in (0, sy)) for sx in (1, -1) for sy in (1, -1)):
                continue
            new = {grid.get(n, n) for n in near(c) if 0 <= n[0] < W and 0 <= n[1] < H} - served - set(halls)
            opts.append((len(new) + rng.random(), c, new))
        if not opts:
            return None
        _, c, new = max(opts)
        halls.append(c)
        free.remove(c)
        served |= new
    for i, c in enumerate(halls):
        place[f"hall{i}"], grid[c] = (*c, 1, 1), f"hall{i}"
    for k, c in zip(ones, free):
        place[k] = (*c, 1, 1)
        grid[c] = k
    pairs = {}
    for (x, y), a in grid.items():
        for dx, dy in ((1, 0), (0, 1)):
            b = grid.get((x + dx, y + dy))
            if b and b != a:
                pairs.setdefault(tuple(sorted((a, b))), []).append(((x, y), (dx, dy)))
    links = {}
    for p, es in pairs.items():
        e = rng.choice(es)
        n = sum(map(is_hall, p))
        table = HALL_LINKS if n else LINKS
        kind = "open" if n == 2 else rng.choices(list(table), table.values())[0]
        links[p] = (kind, e)
    # 문만으로 모두 이어지게, 방마다 문이 둘 이상이 되게 바꾼다
    keys = list(links)
    rng.shuffle(keys)

    def comp():
        par = {k: k for k in place}

        def f(v):
            while par[v] != v:
                v = par[v]
            return v
        for (a, b), (k, _) in links.items():
            if k in ("door", "open"):
                par[f(a)] = f(b)
        return f
    keys.sort(key=lambda p: -sum(map(is_hall, p)))  # 통로에 닿는 방은 통로로 먼저 잇는다
    for a, b in keys:
        f = comp()
        if f(a) != f(b):
            links[(a, b)] = ("door", links[(a, b)][1])
    for room in place:
        if is_hall(room):
            continue
        mine = [p for p in keys if room in p]
        while sum(links[p][0] == "door" for p in mine) < min(2, len(mine)):
            p = rng.choice([p for p in mine if links[p][0] != "door"])
            links[p] = ("door", links[p][1])

    def steps(src):
        """문을 몇 번 지나나. 통로끼리 트인 곳은 세지 않는다."""
        d, dq = {src: 0}, deque([src])
        while dq:
            v = dq.popleft()
            for (a, b), (k, _) in links.items():
                if k in ("door", "open") and v in (a, b):
                    o, n = (b if v == a else a), d[v] + (k == "door")
                    if n < d.get(o, 99):
                        d[o] = n
                        dq.append(o)
        return d

    def cells_from(src):
        d, dq = {src: 0}, deque([src])
        while dq:
            v = dq.popleft()
            for (a, b), (k, _) in links.items():
                if k in ("door", "open") and v in (a, b) and (b if v == a else a) not in d:
                    d[b if v == a else a] = d[v] + 1
                    dq.append(b if v == a else a)
        return d
    dg, dv = steps("gate"), steps("vault")
    far = max(cells_from("gate").values())
    rooms = [k for k in place if not is_hall(k)]
    on_hall = sum(any(is_hall(a if b == k else b) and links[(a, b)][0] == "door" for a, b in keys if k in (a, b)) for k in rooms)
    if not 2 <= dg["vault"] <= 3 or cells_from("gate")["vault"] < 3 or dv["warden"] < 2 or far > 8 or on_hall < 0.55 * len(rooms):
        return None
    if "mess" in place and "kitchen" in place and tuple(sorted(("mess", "kitchen"))) not in pairs:
        return None
    doors = sum(k == "door" for k, _ in links.values())
    walk = doors + sum(k == "open" for k, _ in links.values())
    if walk - len(place) + 1 < 2:
        return None
    return dict(place=place, links=links, W=W, H=H, gate=g, far=far, loops=walk - len(place) + 1, doors=doors, on_hall=on_hall / len(rooms),
                rooms=len(rooms), halls=len(halls), dvault=dg["vault"], start=[k for k in rooms if dv[k] >= 2 and k != "gate"])


def build(players, seed):
    rng = random.Random(seed)
    for t in range(1, 5001):
        m = pack(players, rng)
        if m:
            return m, t
    return None, 5000


COL = {"F": ("#D9D4C6", "#6B6557"), "P": ("#BFD3E6", "#3F6285"), "H": ("#BFE3D2", "#2F6E55"), "D": ("#D8CDEE", "#5B4790"),
       "T": ("#8C887C", "#5A574F"), "K": ("#F2B8A0", "#9A4526")}


def draw_room(r, ox, oy, s):
    w, h = size(r)
    o = [f'<rect x="{ox}" y="{oy}" width="{w*s:.1f}" height="{h*s:.1f}" fill="#F7F4EC" stroke="#3A372F" stroke-width="3"/>']
    for mx, my in mids(r):
        if my in (0, h):
            o.append(f'<line x1="{ox+(mx-1.5)*s:.1f}" x2="{ox+(mx+1.5)*s:.1f}" y1="{oy+my*s:.1f}" y2="{oy+my*s:.1f}" stroke="#E7B24A" stroke-width="4"/>')
        else:
            o.append(f'<line y1="{oy+(my-1.5)*s:.1f}" y2="{oy+(my+1.5)*s:.1f}" x1="{ox+mx*s:.1f}" x2="{ox+mx*s:.1f}" stroke="#E7B24A" stroke-width="4"/>')
    txt = []
    for it in r[5]:
        k, x, y = it[0], ox + it[1] * s, oy + it[2] * s
        if k in COL:
            f, st = COL[k]
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{it[3]*s:.1f}" height="{it[4]*s:.1f}" fill="{f}" stroke="{st}" stroke-width="1"/>')
        elif k == "B":
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+it[3]*s:.1f}" y2="{y+it[4]*s:.1f}" stroke="#4A4A4A" stroke-width="2" stroke-dasharray="3 3"/>')
        elif k == "S":
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.38*s:.1f}" fill="#FFFFFF" stroke="#B5482A" stroke-width="2"/>')
        elif k == "G":
            q = 0.42 * s
            o.append(f'<path d="M{x:.1f} {y-q:.1f}L{x+q:.1f} {y:.1f}L{x:.1f} {y+q:.1f}L{x-q:.1f} {y:.1f}Z" fill="#FFC928" stroke="#8A6200" stroke-width="1.2"/>')
        if len(it) > 5 and it[5]:
            txt.append(f'<text x="{x+it[3]*s/2:.1f}" y="{y+it[4]*s/2+(4 if k != "B" else -6):.1f}" text-anchor="middle" font-size="11.5" fill="#22201B" stroke="#F7F4EC" stroke-width="2.4" paint-order="stroke">{it[5]}</text>')
    return o + txt


def rooms_svg():
    s, gap, top = 17, 34, 44
    unit = CELL * s
    layout = [["gate", "cells", "vault"], ["yard", "warden", "solitary"], ["yard", "guardroom", "evidence"], ["mess", "kitchen", "infirmary"],
              ["bath", "laundry", "pit"], ["ossuary", "chapel", "forge", "visiting"], ["ossuary", "barracks"]]
    o, y, done = [], 70, set()
    width = int(4 * unit + 3 * gap + 60)
    for row in layout:
        x = 30
        for rid in row:
            r = ROOMS[rid]
            if rid not in done:
                o.append(f'<text x="{x}" y="{y-10}" font-size="17" font-weight="600" fill="#22201B">{r[0]} <tspan font-size="12.5" font-weight="400">{r[1]}x{r[2]}칸, 천장 {r[3]:g}m</tspan></text>')
                sub = draw_room(r, x, y, s)
                o += sub
                done.add(rid)
            x += r[1] * unit + (gap if r[1] == 1 else gap * 2) - (0 if r[1] == 1 else gap)
        y += unit + top
    # 2칸 높이 방은 한 줄 사이의 여백만큼 짧아 보이지만 축척은 같다
    assert done == set(ROOMS), set(ROOMS) - done
    lx, ly = 30, y + 4
    for k, n in (("F", "여는 가구"), ("P", "밀고 던지는 것"), ("H", "숨는 곳"), ("D", "장치"), ("K", "모자걸이"), ("T", "고정물")):
        o.append(f'<rect x="{lx}" y="{ly-12}" width="20" height="14" fill="{COL[k][0]}" stroke="{COL[k][1]}"/><text x="{lx+27}" y="{ly}" font-size="14" fill="#22201B">{n}</text>')
        lx += 42 + len(n) * 14 + 14
    o.append(f'<circle cx="{lx+7}" cy="{ly-5}" r="6.5" fill="#fff" stroke="#B5482A" stroke-width="2"/><text x="{lx+20}" y="{ly}" font-size="14" fill="#22201B">해골</text>')
    lx += 66
    o.append(f'<path d="M{lx+7} {ly-13}l8 8l-8 8l-8 -8Z" fill="#FFC928" stroke="#8A6200"/><text x="{lx+22}" y="{ly}" font-size="14" fill="#22201B">보물 자리</text>')
    H = ly + 30
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {H:.0f}" font-family="Pretendard, Malgun Gothic, Apple SD Gothic Neo, sans-serif">'
            f'<rect width="{width}" height="{H:.0f}" fill="#FFFFFF"/><text x="30" y="32" font-size="20" font-weight="600" fill="#22201B">지하감옥의 방 {len(ROOMS)}개 (노란 선은 이음이 날 수 있는 자리)</text>' + "".join(o) + "</svg>")


def map_svg(m):
    u, ox, oy = 150, 40, 60
    o = []
    tone = {"gate": "#FBE3A2", "vault": "#FFC928", "warden": "#D8CDEE", "yard": "#DCE8D3", "cells": "#D5E1EC"}
    for k, (x, y, w, h) in m["place"].items():
        o.append(f'<rect x="{ox+x*u+3}" y="{oy+y*u+3}" width="{w*u-6}" height="{h*u-6}" fill="{"#B9B2A2" if is_hall(k) else tone.get(k, "#F1EDE2")}" stroke="#3A372F" stroke-width="3"/>')
        o.append(f'<text x="{ox+(x+w/2)*u}" y="{oy+(y+h/2)*u+6}" text-anchor="middle" font-size="17" font-weight="600" fill="#22201B">{label(k)}</text>')
    st = {"door": ("#E7962A", 12, ""), "bars": ("#4A4A4A", 6, "4 4"), "crack": ("#B5482A", 8, "10 5"), "hatch": ("#2F6E55", 10, ""), "open": ("#B9B2A2", 10, "")}
    ln = {"door": 34, "bars": 46, "crack": 34, "hatch": 16, "open": 60}
    for kind, ((x, y), (dx, dy)) in m["links"].values():
        c, w, da = st[kind]
        cx, cy, q = ox + (x + .5 + dx / 2) * u, oy + (y + .5 + dy / 2) * u, ln[kind] / 2
        a = (cx, cy - q, cx, cy + q) if dx else (cx - q, cy, cx + q, cy)
        o.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%d"%s/>' % (*a, c, w, f' stroke-dasharray="{da}"' if da else ""))
    gx = ox + (m["gate"][0] + .5) * u
    gy = oy + m["H"] * u
    o.append(f'<line x1="{gx-20}" x2="{gx+20}" y1="{gy-2}" y2="{gy-2}" stroke="#E7962A" stroke-width="12"/><text x="{gx}" y="{gy+24}" text-anchor="middle" font-size="15" fill="#22201B">밖, 짐칸</text>')
    W = ox * 2 + m["W"] * u
    ly = gy + 56
    lx = ox
    for k, n in (("door", "문"), ("bars", "창살 창"), ("crack", "금 간 벽"), ("hatch", "개구멍")):
        c, w, da = st[k]
        o.append(f'<line x1="{lx}" x2="{lx+30}" y1="{ly-5}" y2="{ly-5}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{da}{chr(34)}" if da else ""}/><text x="{lx+38}" y="{ly}" font-size="15" fill="#22201B">{n}</text>')
        lx += 130
    H = ly + 26
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" font-family="Pretendard, Malgun Gothic, Apple SD Gothic Neo, sans-serif"><rect width="{W}" height="{H:.0f}" fill="#FFFFFF"/>'
            f'<text x="{ox}" y="36" font-size="19" font-weight="600" fill="#22201B">4인 지하감옥의 예 ({m["W"]}x{m["H"]}칸, {m["W"]*14}x{m["H"]*14}m, 방 {m["rooms"]}개, 통로 {m["halls"]}칸)</text>' + "".join(o) + "</svg>")


def main():
    fail = 0
    print("방            가구  해골  보물  가장 넓은 빈 바닥")
    for rid, r in ROOMS.items():
        bad, empty, c = check_room(rid, r)
        n = sum(c[k] for k in "FPHDK")
        print(f"{r[0]:8s} {n:5d} {c['S']:5d} {c['G']:5d}   {empty:4.1f}m  {'' if not bad else 'X'}")
        for b in bad:
            print("   ", b)
        limit = 6.6 if rid == "yard" else 4.3
        if empty > limit:
            print("    빈 바닥이 넓다", round(empty, 1), ">", limit)
            fail += 1
        fail += len(bad)
    runs = 300
    for p in SIZES:
        ms = [build(p, s) for s in range(runs)]
        good = [m for m, _ in ms if m]
        if len(good) < runs:
            fail += 1
        avg = lambda f: sum(f(m) for m in good) / len(good)
        use = Counter(k for m in good for k in m["place"])
        print(f"{p}인 {SIZES[p]} 성공 {len(good)}/{runs}, 시도 최대 {max(t for _, t in ms)}, 방 {avg(lambda m: m['rooms']):.1f}, 통로 문이 있는 방 {avg(lambda m: m['on_hall']):.0%}, 문 {avg(lambda m: m['doors']):.1f}, "
              f"이음 {avg(lambda m: len(m['links'])):.1f}, 고리 최소 {min(m['loops'] for m in good)} 평균 {avg(lambda m: m['loops']):.1f}, 가장 먼 방 {max(m['far'] for m in good)}칸, "
              f"소장 시작 후보 최소 {min(len(m['start']) for m in good)}, 배치 종류 {len({tuple(sorted(m['place'].items())) for m in good})}")
        print("    나오는 비율", {ROOMS[k][0]: round(use[k] / len(good), 2) for k in ROOMS if not ROOMS[k][4]})
    m = next(m for m in (build(4, s)[0] for s in range(200)) if {"mess", "kitchen", "laundry"} <= set(m["place"]) and m["place"]["yard"][0] in (1, 2))
    (ART / "prison-rooms.svg").write_text(rooms_svg(), encoding="utf-8", newline="\n")
    (ART / "prison-map.svg").write_text(map_svg(m), encoding="utf-8", newline="\n")
    print("실패", fail)
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
