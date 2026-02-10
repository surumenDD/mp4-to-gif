# mp4_to_gif (MoviePy v2.0)

MP4動画ファイルをGIFアニメーションに変換するCLIツール。  
MoviePy v2.0系に対応しており、動画の解像度（Width/Height）を維持したままGIFとして書き出す。

---

## 特徴

- MP4 → GIF 変換
- 複数ファイルの一括変換に対応
- `--start` / `--end` で区間指定が可能
- `--fps` でGIFのフレームレート指定が可能
- `--output-dir` で出力先ディレクトリ指定が可能
- MoviePy v2.0のAPI変更（`subclip` → `subclipped`）に対応

---

## 必要要件

- Python 3.x
- moviepy (v2.0.0 以降)

> 補足: GIF変換は内部的に ffmpeg を利用する。環境によっては別途 ffmpeg のインストールが必要になる。

---

## インストール

```bash
uv sync
```
---

## 使い方

### 単一ファイルを変換（入力ファイルと同じディレクトリに出力）

```bash
uv run python mp4_to_gif.py video.mp4
```

### 複数ファイルを一度に変換

```bash
uv run python mp4_to_gif.py video1.mp4 video2.mp4 video3.mp4
```

### 出力先ディレクトリを指定

```bash
uv run python mp4_to_gif.py video.mp4 --output-dir ./output
```

### フレームレートを指定

```bash
uv run python mp4_to_gif.py video.mp4 --fps 20
```

### 特定区間だけを変換

```bash
uv run python mp4_to_gif.py video.mp4 --start 5 --end 15
```

### 全オプション例

```bash
uv run python mp4_to_gif.py video1.mp4 video2.mp4 --start 10 --end 30 --fps 20 --output-dir ./output
```

---

## オプション

| オプション          |        型 | デフォルト | 説明                       |
| -------------- | -------: | ----: | ------------------------ |
| `inputs`       | str(複数可) |     - | 変換したい動画ファイル（相対パス可）       |
| `--start`      |    float |  None | 開始時間（秒）。未指定の場合は 0 秒      |
| `--end`        |    float |  None | 終了時間（秒）。未指定の場合は動画末尾      |
| `--fps`        |      int |    15 | GIFのフレームレート              |
| `--output-dir` |      str |  None | 出力先ディレクトリ。未指定の場合は入力と同じ場所 |

---

## 出力ファイル名

* `video.mp4` → `video.gif`
* `--output-dir` を指定した場合は、そのディレクトリ配下に保存する

---

## よくあるエラー

### `moviepy` が見つからない

```text
エラー: moviepyが見つかりません。'pip install moviepy' を実行してください。
```

対処: `uv sync` を実行する。

### `ffmpeg` 関連のエラーが出る

環境に `ffmpeg` が入っていない可能性がある。OSに合わせて `ffmpeg` をインストールする。

---

