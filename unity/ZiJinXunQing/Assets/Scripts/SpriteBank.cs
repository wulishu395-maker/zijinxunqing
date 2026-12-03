using System.Collections.Generic;
using UnityEngine;

/// <summary>运行时从 Resources 读取像素图并切成 Sprite，避免任何手工导入设置。</summary>
public static class SpriteBank
{
    public const float PPU = 16f;

    static readonly Dictionary<string, Texture2D> cache = new Dictionary<string, Texture2D>();

    public static Texture2D Tex(string name)
    {
        if (cache.TryGetValue(name, out var t) && t != null) return t;
        t = Resources.Load<Texture2D>("Art/" + name);
        if (t != null)
        {
            t.filterMode = FilterMode.Point;
            t.wrapMode = TextureWrapMode.Clamp;
        }
        cache[name] = t;
        return t;
    }

    public static Sprite Full(string name, Vector2 pivot)
    {
        var t = Tex(name);
        if (t == null) return null;
        return Sprite.Create(t, new Rect(0, 0, t.width, t.height), pivot, PPU, 0, SpriteMeshType.FullRect);
    }

    /// <summary>从横向精灵表中切一帧（原点在左下角）</summary>
    public static Sprite[] Sheet(string name, int cw, int ch, int count, Vector2 pivot)
    {
        var t = Tex(name);
        var arr = new Sprite[count];
        if (t == null) return arr;
        int y = t.height - ch;
        for (int i = 0; i < count; i++)
            arr[i] = Sprite.Create(t, new Rect(i * cw, y, cw, ch), pivot, PPU, 0, SpriteMeshType.FullRect);
        return arr;
    }

    public static SpriteRenderer MakeSprite(string img, Vector2 pivot, float xPx, float yPx, int order, Transform parent)
    {
        var go = new GameObject(img);
        go.transform.SetParent(parent, false);
        go.transform.position = new Vector3(xPx / PPU, yPx / PPU, 0f);
        var sr = go.AddComponent<SpriteRenderer>();
        sr.sprite = Full(img, pivot);
        sr.sortingOrder = order;
        return sr;
    }

    /// <summary>平铺渲染（地面 / 城墙 / 平台）</summary>
    public static SpriteRenderer MakeTiled(string img, float xPx, float yPx, float wPx, float hPx, int order, Transform parent)
    {
        var go = new GameObject("Tiled_" + img);
        go.transform.SetParent(parent, false);
        go.transform.position = new Vector3(xPx / PPU, yPx / PPU, 0f);
        var sr = go.AddComponent<SpriteRenderer>();
        sr.sprite = Full(img, new Vector2(0f, 0f));
        sr.drawMode = SpriteDrawMode.Tiled;
        sr.tileMode = SpriteTileMode.Continuous;
        sr.size = new Vector2(wPx / PPU, hPx / PPU);
        sr.sortingOrder = order;
        return sr;
    }
}
