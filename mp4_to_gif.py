"""
MP4動画ファイルをGIFアニメーションに変換するCLIツール (MoviePy v2.0対応)
========================================================================

指定されたMP4ファイルを読み込み、解像度（Width/Height）を維持したまま
GIFファイルとして保存します。

依存ライブラリ:
    moviepy (v2.0.0以降)

実行例:
    # 単一ファイルを変換（入力ファイルと同じディレクトリに出力）
    $ python mp4_to_gif.py video.mp4
    
    # 複数ファイルを一度に変換
    $ python mp4_to_gif.py video1.mp4 video2.mp4 video3.mp4
    
    # 出力先ディレクトリを指定
    $ python mp4_to_gif.py video.mp4 --output-dir ./output
    
    # フレームレートを指定
    $ python mp4_to_gif.py video.mp4 --fps 20
    
    # 特定の区間だけを変換
    $ python mp4_to_gif.py video.mp4 --start 5 --end 15
    
    # 全オプションを使用した例
    $ python mp4_to_gif.py video1.mp4 video2.mp4 --start 10 --end 30 --fps 20 --output-dir ./output
    
    # uvを使用する場合
    $ uv run python mp4_to_gif.py movie/video.mp4 --output-dir output/gif_full
"""

import argparse
import os
import sys

# MoviePy v2.0対応のインポート
try:
    from moviepy import VideoFileClip
except ImportError:
    print("エラー: moviepyが見つかりません。'pip install moviepy' を実行してください。")
    sys.exit(1)

def convert_mp4_to_gif(input_paths, start_time, end_time, fps, output_dir):
    # 出力ディレクトリの作成（指定がある場合）
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        print(f"出力先ディレクトリ: {output_dir}")

    for input_path in input_paths:
        # ファイルの存在確認
        if not os.path.exists(input_path):
            print(f"エラー: ファイルが見つかりません -> {input_path}")
            continue

        try:
            # 動画の読み込み
            clip = VideoFileClip(input_path)
            
            # 出力ファイルパスの生成
            filename = os.path.basename(input_path)       # 例: video.mp4
            name_without_ext = os.path.splitext(filename)[0] # 例: video
            
            if output_dir:
                # 指定ディレクトリ/video.gif
                output_path = os.path.join(output_dir, f"{name_without_ext}.gif")
            else:
                # 入力ファイルと同じ場所/video.gif
                input_dir = os.path.dirname(input_path)
                output_path = os.path.join(input_dir, f"{name_without_ext}.gif")

            # 開始・終了時間の処理
            s_time = start_time if start_time is not None else 0
            e_time = end_time if end_time is not None else clip.duration

            # 【修正点】subclip -> subclipped に変更
            final_clip = clip.subclipped(s_time, min(e_time, clip.duration))

            print(f"変換中: {filename} -> {os.path.basename(output_path)}")
            print(f"サイズ: {final_clip.w}x{final_clip.h}, 区間: {s_time}s ~ {e_time}s")

            # GIF書き出し
            final_clip.write_gif(output_path, fps=fps, logger="bar")
            
            # メモリ解放
            final_clip.close()
            clip.close()
            print(f"完了: {output_path}\n" + "-"*30)

        except Exception as e:
            print(f"エラーが発生しました ({input_path}): {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MP4をGIFに変換するツール（MoviePy v2.0対応）")
    
    parser.add_argument('inputs', nargs='+', help='変換したい動画ファイル（相対パス可）')
    parser.add_argument('--start', type=float, default=None, help='開始時間（秒）')
    parser.add_argument('--end', type=float, default=None, help='終了時間（秒）')
    parser.add_argument('--fps', type=int, default=15, help='GIFのフレームレート')
    parser.add_argument('--output-dir', type=str, default=None, help='出力先のディレクトリパス')

    args = parser.parse_args()

    convert_mp4_to_gif(args.inputs, args.start, args.end, args.fps, args.output_dir)