using UnityEngine;

public class Backdrop
{
    public string img;
    public float x, y, scale;
    public Backdrop(string img, float x, float y, float scale)
    {
        this.img = img; this.x = x; this.y = y; this.scale = scale;
    }
}

/// <summary>关卡数据（单位：像素，原点左下，地面顶部 y=208）——与网页版 LEVELS 一一对应</summary>
public class LevelDef
{
    public string name;
    public string objective;
    public float width;
    public Vector2 spawn;
    public Rect[] solids;
    public Rect[] platforms;
    public Vector2[] shards;
    public Vector2[] hearts;
    public Vector3[] guards;   // x, 巡逻左界, 巡逻右界
    public bool hasBoss;
    public Vector3 boss;
    public Vector2 checkpoint;
    public bool hasGate;
    public float gateX;
    public bool hasPrincess;
    public float princessX;
    public float[] trees;
    public float[] lanterns;
    public float[] lions;
    public float[] towers;
    public Backdrop[] backdrops;
    public string bg;          // city | temple
}

public static class Levels
{
    public const float GROUND = 208f;

    public static LevelDef[] All()
    {
        return new[]
        {
            new LevelDef
            {
                name = "第一章 · 紫禁城",
                objective = "沿御道向北，避机关登宫檐，集齐三枚凤钗碎片",
                width = 4700f,
                spawn = new Vector2(70f, GROUND),
                bg = "city",
                solids = new[]
                {
                    new Rect(0f, 208f, 880f, 70f),
                    new Rect(950f, 208f, 760f, 70f),
                    new Rect(1790f, 208f, 830f, 70f),
                    new Rect(2700f, 208f, 940f, 70f),
                    new Rect(3710f, 208f, 990f, 70f),
                },
                // 平台的 x/y 与网页版一致；会塌的瓦与移动铜台在这里按静止平台处理
                platforms = new[]
                {
                    new Rect(2060f, 44f, 54f, 12f),
                    new Rect(4330f, 60f, 60f, 12f),
                    new Rect(1290f, 80f, 70f, 12f),
                    new Rect(2120f, 80f, 66f, 12f),
                    new Rect(2970f, 80f, 66f, 12f),
                    new Rect(3570f, 90f, 56f, 12f),
                    new Rect(3860f, 90f, 62f, 12f),
                    new Rect(4070f, 90f, 60f, 12f),
                    new Rect(1362f, 96f, 50f, 12f),
                    new Rect(3960f, 96f, 58f, 12f),
                    new Rect(490f, 108f, 66f, 12f),
                    new Rect(1200f, 112f, 62f, 12f),
                    new Rect(1380f, 112f, 64f, 12f),
                    new Rect(2040f, 112f, 60f, 12f),
                    new Rect(2200f, 112f, 60f, 12f),
                    new Rect(2880f, 112f, 62f, 12f),
                    new Rect(3060f, 112f, 62f, 12f),
                    new Rect(3902f, 112f, 54f, 12f),
                    new Rect(2470f, 120f, 52f, 12f),
                    new Rect(3480f, 120f, 60f, 12f),
                    new Rect(3770f, 120f, 58f, 12f),
                    new Rect(4160f, 120f, 64f, 12f),
                    new Rect(3440f, 126f, 56f, 12f),
                    new Rect(380f, 140f, 64f, 12f),
                    new Rect(1640f, 140f, 60f, 12f),
                    new Rect(1100f, 144f, 66f, 12f),
                    new Rect(1470f, 144f, 70f, 12f),
                    new Rect(1950f, 144f, 62f, 12f),
                    new Rect(2280f, 144f, 66f, 12f),
                    new Rect(2790f, 144f, 66f, 12f),
                    new Rect(3150f, 144f, 66f, 12f),
                    new Rect(3680f, 150f, 64f, 12f),
                    new Rect(4260f, 150f, 70f, 12f),
                    new Rect(566f, 172f, 70f, 12f),
                    new Rect(260f, 176f, 86f, 12f),
                    new Rect(1000f, 176f, 78f, 12f),
                    new Rect(1560f, 176f, 74f, 12f),
                    new Rect(1850f, 176f, 74f, 12f),
                    new Rect(2360f, 176f, 70f, 12f),
                    new Rect(2700f, 176f, 80f, 12f),
                    new Rect(3240f, 176f, 72f, 12f),
                },
                shards = new[] { new Vector2(1298f, 56f), new Vector2(2130f, 56f), new Vector2(3872f, 66f) },
                hearts = new[]
                {
                    new Vector2(1012f, 148f), new Vector2(2372f, 148f), new Vector2(3168f, 116f), new Vector2(4272f, 122f),
                },
                guards = new[]
                {
                    new Vector3(760f, 640f, 862f),
                    new Vector3(1500f, 1170f, 1690f),
                    new Vector3(1900f, 1810f, 2600f),
                    new Vector3(2740f, 2705f, 2960f),
                    new Vector3(2960f, 2705f, 3230f),
                    new Vector3(3350f, 3270f, 3630f),
                    new Vector3(3900f, 3720f, 4100f),
                    new Vector3(4420f, 4280f, 4620f),
                },
                hasBoss = false,
                boss = new Vector3(0f, 0f, 0f),
                checkpoint = new Vector2(2726f, GROUND),
                hasGate = true,
                gateX = 4560f,
                hasPrincess = false,
                princessX = -999f,
                trees = new[] { 180f, 560f, 800f, 1060f, 1440f, 1760f, 2080f, 2380f, 2660f, 3040f, 3400f, 3600f, 4360f },
                lanterns = new[] { 320f, 900f, 1460f, 2140f, 2900f, 3420f, 4200f },
                lions = new[] { 3560f, 4440f },
                towers = new[] { 1180f, 3350f },
                backdrops = new[]
                {
                    new Backdrop("bld_hall_big", 2880f, 32f, 1.3f),
                    new Backdrop("bld_hall_small", 760f, 74f, 1.0f),
                    new Backdrop("bld_hall_big", 1560f, 52f, 1.0f),
                    new Backdrop("bld_hall_small", 2260f, 80f, 0.95f),
                    new Backdrop("bld_hall_small", 4180f, 62f, 1.0f),
                },
            },
            new LevelDef
            {
                name = "第二章 · 天坛",
                objective = "穿过长廊机关，登上圜丘坛三层，击退统领救出公主",
                width = 3900f,
                spawn = new Vector2(70f, GROUND),
                bg = "temple",
                solids = new[]
                {
                    new Rect(0f, 208f, 760f, 70f),
                    new Rect(830f, 208f, 760f, 70f),
                    new Rect(1660f, 208f, 900f, 70f),
                    new Rect(2630f, 208f, 1270f, 70f),
                    new Rect(2700f, 176f, 720f, 40f),
                    new Rect(2760f, 144f, 600f, 34f),
                    new Rect(2820f, 112f, 480f, 34f),
                    new Rect(2880f, 80f, 360f, 34f),
                },
                // 平台的 x/y 与网页版一致；会塌的瓦与移动铜台在这里按静止平台处理
                platforms = new[]
                {
                    new Rect(1960f, 96f, 60f, 12f),
                    new Rect(2112f, 96f, 50f, 12f),
                    new Rect(1452f, 100f, 52f, 12f),
                    new Rect(1080f, 104f, 58f, 12f),
                    new Rect(1330f, 104f, 58f, 12f),
                    new Rect(2500f, 122f, 56f, 12f),
                    new Rect(1860f, 128f, 64f, 12f),
                    new Rect(2060f, 128f, 62f, 12f),
                    new Rect(2320f, 128f, 60f, 12f),
                    new Rect(980f, 136f, 56f, 12f),
                    new Rect(1180f, 136f, 60f, 12f),
                    new Rect(2200f, 158f, 74f, 12f),
                    new Rect(1750f, 160f, 84f, 12f),
                    new Rect(2440f, 160f, 70f, 12f),
                    new Rect(300f, 168f, 80f, 12f),
                    new Rect(880f, 168f, 70f, 12f),
                    new Rect(1280f, 168f, 74f, 12f),
                },
                shards = new Vector2[0],
                hearts = new[]
                {
                    new Vector2(820f, 184f), new Vector2(1560f, 184f), new Vector2(2400f, 130f), new Vector2(2900f, 56f),
                },
                guards = new[]
                {
                    new Vector3(1300f, 900f, 1560f),
                    new Vector3(2100f, 1700f, 2520f),
                    new Vector3(2760f, 2700f, 3400f),
                },
                hasBoss = true,
                boss = new Vector3(3100f, 2920f, 3220f),
                checkpoint = new Vector2(2500f, GROUND),
                hasGate = false,
                gateX = -999f,
                hasPrincess = true,
                princessX = 3178f,
                trees = new[] { 120f, 420f, 660f, 900f, 1240f, 1600f, 2000f, 2380f, 2560f },
                lanterns = new[] { 300f, 800f, 1500f, 2100f, 2500f },
                lions = new float[0],
                towers = new[] { 1780f },
                backdrops = new[]
                {
                    new Backdrop("bld_pavilion", 2450f, 10f, 1.05f),
                    new Backdrop("bld_pavilion", 640f, 54f, 0.7f),
                    new Backdrop("bld_hall_small", 1500f, 78f, 0.95f),
                },
            },
        };
    }
}
