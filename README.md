# pairwise-cast-screen

## 领域

应用开发

## 主题

投屏与播放同步

## 说明

比例按原画幅、音频按投屏路由、重连按进度恢复。

## 目录

- `mobile/__init__.py`
- `mobile/castscreen.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_castscreen.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
