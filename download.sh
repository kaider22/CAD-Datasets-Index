#!/bin/bash
# CAD Datasets 一键下载脚本
# 用法: bash download.sh [dataset_name]
# 示例: bash download.sh markov-cad-1000h

set -e

BASE_DIR="${HOME}/Datasets"

mkdir -p "$BASE_DIR"/{CAD,GUI}

download_markov_cad_1000h() {
    echo ">>> 下载 Markov CAD 1000 Hours (约256GB，请耐心等待)..."
    huggingface-cli download markov-ai/cad-1000-hours \
        --repo-type dataset \
        --local-dir "$BASE_DIR/CAD/markov-cad-1000h"
    echo "✅ Markov CAD 1000h 下载完成"
}

download_computer_use_large() {
    echo ">>> 下载 Computer-Use Large (约152GB)..."
    huggingface-cli download markov-ai/computer-use-large \
        --repo-type dataset \
        --local-dir "$BASE_DIR/GUI/computer-use-large"
    echo "✅ computer-use-large 下载完成"
}

download_agentnet() {
    echo ">>> 下载 AgentNet..."
    huggingface-cli download xlangai/AgentNet \
        --repo-type dataset \
        --local-dir "$BASE_DIR/GUI/agentnet"
    echo "✅ AgentNet 下载完成"
}

download_whucad() {
    echo ">>> 克隆 WHUCAD..."
    git clone --depth 1 https://github.com/fazhihe/HPSketch "$BASE_DIR/CAD/whucad-hpsketch"
    git clone --depth 1 https://github.com/fazhihe/WHUCAD "$BASE_DIR/CAD/whucad-3d"
    echo "✅ WHUCAD 克隆完成"
}

download_mm_cad() {
    echo ">>> 克隆 MM-CAD..."
    git clone --depth 1 https://github.com/exanos/MMCAD "$BASE_DIR/CAD/mm-cad"
    echo "✅ MM-CAD 克隆完成（数据集文件需单独从 HuggingFace 下载）"
}

download_seek_cad() {
    echo ">>> 克隆 Seek-CAD..."
    git clone --depth 1 https://github.com/Sunny-Hack/Seek-CAD "$BASE_DIR/CAD/seek-cad"
    echo "✅ Seek-CAD 克隆完成（模型文件需从 Google Drive 单独下载）"
}

download_all_small() {
    echo ">>> 下载所有小数据集（<10GB）..."
    download_whucad
    download_seek_cad
    download_mm_cad
    echo "✅ 全部小数据集完成"
}

case "${1:-all}" in
    markov-cad-1000h|mcad)
        download_markov_cad_1000h
        ;;
    computer-use-large|cual)
        download_computer_use_large
        ;;
    agentnet)
        download_agentnet
        ;;
    whucad)
        download_whucad
        ;;
    mm-cad)
        download_mm_cad
        ;;
    seek-cad)
        download_seek_cad
        ;;
    all-small|small)
        download_all_small
        ;;
    all)
        echo "⚠️  全部下载将占用 600GB+ 空间，确认继续？(y/N)"
        read -r confirm
        if [[ "$confirm" == "y" || "$confirm" == "Y" ]]; then
            download_all_small
            download_agentnet
            download_markov_cad_1000h
        else
            echo "已取消，使用 'bash download.sh <dataset_name>' 按需下载"
        fi
        ;;
    *)
        echo "可用命令："
        echo "  markov-cad-1000h   - Markov CAD 1000h (256GB)"
        echo "  computer-use-large - Computer-Use Large (152GB)"
        echo "  agentnet           - AgentNet (约10GB)"
        echo "  whucad             - 武汉大学 WHUCAD"
        echo "  mm-cad             - MM-CAD"
        echo "  seek-cad           - Seek-CAD"
        echo "  all-small          - 下载所有小数据集"
        echo ""
        echo "示例: bash download.sh markov-cad-1000h"
        ;;
esac
