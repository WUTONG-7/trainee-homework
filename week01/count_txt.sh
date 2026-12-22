#!/bin/bash

# 判断是否传入文件夹参数
if [ $# -ne 1 ]; then
    echo "用法：$0 目标文件夹路径"
    exit 1
fi

target_dir="$1"

# 判断文件夹是否存在
if [ ! -d "$target_dir" ]; then
    echo "错误：文件夹 $target_dir 不存在"
    exit 1
fi

# 统计 txt 文件数量
txt_count=$(find "$target_dir" -type f -name "*.txt" | wc -l)

echo "文件夹【$target_dir】内 .txt 文件数量：$txt_count"
