using System.Collections.Generic;
using System.Linq;
using UnityEngine;

public enum GameState { Title, Play, Transition, Dead, Ending }

public struct Solid
{
    public Rect r;
    public bool oneWay;
    public Solid(Rect r, bool oneWay) { this.r = r; this.oneWay = oneWay; }
}

public class Pickup
{
    public float x, y;
    public bool got;
    public bool isHeart;
    public GameObject go;
    public SpriteRenderer sr;
    public float phase;
}

/// <summary>
/// 紫禁寻卿 · Unity 2D 原型
/// 全部内容（相机、关卡、角色、HUD）在运行时生成，打开任意场景按 Play 即可。
/// </summary>
[DefaultExecutionOrder(-100)]
public class GameManager : MonoBehaviour
{
    public static GameManager I;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void AutoBoot()
    {
        if (I != null) return;
        var go = new GameObject("ZiJinXunQing");
        go.AddComponent<GameManager>();
    }

    // ---- 状态 ----
    public GameState state = GameState.Title;
    public LevelDef Def;
    public LevelDef[] allLevels;
    public int levelIndex;
    public PlayerCtl player;
    public readonly List<EnemyCtl> enemies = new List<EnemyCtl>();
    public readonly List<Pickup> pickups = new List<Pickup>();
    public readonly List<Solid> Solids = new List<Solid>();
    public int shards, shardTotal, attackId;
    public bool bossDead;
    public Vector2 Checkpoint;
    public float camX, fade, shake, time, deadTimer, transTimer, toastTimer;
    public string toastText = "";
    public Camera cam;

    GameObject levelRoot;
    readonly List<SpriteRenderer> clouds = new List<SpriteRenderer>();
    SpriteRenderer princessSprite;
    Sprite[] princessFrames;
    float cloudT;

    const float VIEW_H = 270f / 16f;
    const float VIEW_W = 30f;
    const float PX = 1f / 16f;

    void Awake()
    {
        if (I != null && I != this) { Destroy(gameObject); return; }
        I = this;
        Application.targetFrameRate = 60;

        SetupCamera();
        SetupAudio();
        allLevels = Levels.All();
        LoadLevel(0);
        state = GameState.Title;

        if (FindObjectOfType<GameHUD>() == null) gameObject.AddComponent<GameHUD>();
    }

    void SetupCamera()
    {
        cam = Camera.main;
        if (cam == null)
        {
            var go = new GameObject("Main Camera");
            go.tag = "MainCamera";
            cam = go.AddComponent<Camera>();
            go.AddComponent<AudioListener>();
        }
        cam.orthographic = true;
        cam.orthographicSize = VIEW_H * 0.5f;
        cam.clearFlags = CameraClearFlags.SolidColor;
        cam.backgroundColor = new Color32(95, 169, 216, 255);
        cam.transform.position = new Vector3(0f, VIEW_H * 0.5f, -10f);

        // 渐变天空（跟随相机）
        var tex = MakeSky();
        var sprite = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(0.5f, 0.5f), 16f);
        var skyGo = new GameObject("Sky");
        skyGo.transform.SetParent(cam.transform, false);
        skyGo.transform.localPosition = new Vector3(0f, 0f, 5f);
        skyGo.transform.localScale = new Vector3(1.3f, 1.3f, 1f);
        var sr = skyGo.AddComponent<SpriteRenderer>();
        sr.sprite = sprite;
        sr.sortingOrder = -100;

        // 云
        var cloudSprite = SpriteBank.Full("prop_cloud", new Vector2(0.5f, 0.5f));
        for (int i = 0; i < 7; i++)
        {
            var c = new GameObject("Cloud");
            c.transform.SetParent(transform, false);
            var csr = c.AddComponent<SpriteRenderer>();
            csr.sprite = cloudSprite;
            csr.sortingOrder = -70;
            csr.color = new Color(1f, 1f, 1f, 0.92f);
            int wi = Mathf.RoundToInt(cloudSprite.texture.width / 16f);
            float scale = 0.9f + (i % 3) * 0.25f;
            c.transform.localScale = new Vector3(scale, scale, 1f);
            c.transform.position = new Vector3(i * 6.2f, 12.5f + (i % 4) * 1.3f, 0f);
            clouds.Add(csr);
        }
    }

    Texture2D MakeSky()
    {
        int w = 480, h = 270;
        var t = new Texture2D(w, h, TextureFormat.RGBA32, false);
        var top = new Color32(95, 169, 216, 255);
        var mid = new Color32(158, 212, 234, 255);
        var low = new Color32(220, 238, 243, 255);
        var hor = new Color32(242, 228, 200, 255);
        var px = new Color32[w * h];
        for (int y = 0; y < h; y++)
        {
            float f = y / (float)(h - 1);
            Color c = f < 0.45f ? Color.Lerp(low, mid, f / 0.45f)
                    : f < 0.78f ? Color.Lerp(mid, top, (f - 0.45f) / 0.33f)
                    : Color.Lerp(hor, low, (f - 0.78f) / 0.22f);
            for (int x = 0; x < w; x++) px[y * w + x] = c;
        }
        t.SetPixels32(px);
        t.filterMode = FilterMode.Bilinear;
        t.wrapMode = TextureWrapMode.Clamp;
        t.Apply();
        return t;
    }

    void SetupAudio()
    {
        var s = gameObject.AddComponent<AudioSource>();
        s.playOnAwake = false;
        Sfx.Init(s);
    }

    // ================= 关卡 =================
    public void LoadLevel(int index)
    {
        levelIndex = index;
        Def = allLevels[index];
        if (levelRoot != null) Destroy(levelRoot);
        levelRoot = new GameObject("Level_" + index);
        Solids.Clear();
        enemies.Clear();
        pickups.Clear();
        bossDead = false;
        shards = 0;
        shardTotal = Def.shards.Length;

        BuildBackground();
        BuildTerrain();
        BuildDecor();
        BuildActors();

        Checkpoint = new Vector2(Def.spawn.x * PX, Def.spawn.y * PX);
        camX = Mathf.Clamp(player.x - VIEW_W * 0.42f, 0f, Def.width * PX - VIEW_W);
        fade = 0f;
    }

    void BuildBackground()
    {
        foreach (var b in Def.backdrops)
        {
            var sr = SpriteBank.MakeSprite(b.img, new Vector2(0.5f, 0f), b.x, 0f, -60, levelRoot.transform);
            var h = sr.sprite.texture.height * b.scale;
            sr.transform.position = new Vector3(b.x * PX, (b.y + h) * PX, 0f);
            sr.transform.localScale = new Vector3(b.scale, b.scale, 1f);
        }

        // 宫墙 / 园墙
        SpriteBank.MakeTiled("bld_wall", 0f, 138f, Def.width, 70f, -50, levelRoot.transform);
    }

    void BuildTerrain()
    {
        foreach (var s in Def.solids)
        {
            SpriteBank.MakeTiled("tile_ground_top", s.x, s.y, s.width, 16f, -40, levelRoot.transform);
            SpriteBank.MakeTiled("tile_ground_fill", s.x, s.y + 16f, s.width, 54f, -41, levelRoot.transform);
            Solids.Add(new Solid(new Rect(s.x * PX, s.y * PX, s.width * PX, s.height * PX), false));
        }
        foreach (var p in Def.platforms)
        {
            SpriteBank.MakeTiled("tile_stone", p.x, p.y, p.width, 16f, -30, levelRoot.transform);
            Solids.Add(new Solid(new Rect(p.x * PX, p.y * PX, p.width * PX, p.height * PX), true));
        }

        // 水面（缺口）
        var sorted = Def.solids.OrderBy(s => s.x).ToArray();
        for (int i = 0; i < sorted.Length - 1; i++)
        {
            float gx = sorted[i].x + sorted[i].width;
            float gw = sorted[i + 1].x - gx;
            if (gw <= 0f) continue;
            SpriteBank.MakeTiled("tile_water_0", gx, 208f, gw, 62f, -35, levelRoot.transform);
        }
    }

    void BuildDecor()
    {
        foreach (var x in Def.trees)
            SpriteBank.MakeSprite("prop_tree", new Vector2(0.5f, 0f), x, 210f, -20, levelRoot.transform);
        foreach (var x in Def.lanterns)
            SpriteBank.MakeSprite("prop_lantern", new Vector2(0.5f, 0f), x, 210f, -20, levelRoot.transform);
        foreach (var x in Def.lions)
            SpriteBank.MakeSprite("prop_lion", new Vector2(0.5f, 0f), x, 209f, -20, levelRoot.transform);

        if (Def.hasGate)
            SpriteBank.MakeSprite("prop_gate", new Vector2(0.5f, 0f), Def.gateX, 210f, -15, levelRoot.transform);

        if (Def.hasPrincess)
        {
            princessFrames = SpriteBank.Sheet("princess_sprite", 32, 48, 2, new Vector2(0.5f, 0f));
            princessSprite = SpriteBank.MakeSprite("princess_sprite", new Vector2(0.5f, 0f), Def.princessX, 208f, 5, levelRoot.transform);
            princessSprite.sprite = princessFrames[0];
        }
    }

    void BuildActors()
    {
        player = new PlayerCtl();
        player.Init(levelRoot.transform);
        player.x = Def.spawn.x * PX;
        player.y = Def.spawn.y * PX;
        player.hp = 5;
        player.Respawn(player.x, player.y);
        player.invuln = 0f;

        foreach (var g in Def.guards)
        {
            var e = new EnemyCtl();
            e.Init(levelRoot.transform, false, g.x * PX, g.y, g.z);
            enemies.Add(e);
        }
        if (Def.hasBoss)
        {
            var b = new EnemyCtl();
            b.Init(levelRoot.transform, true, Def.boss.x * PX, Def.boss.y, Def.boss.z);
            enemies.Add(b);
        }

        foreach (var s in Def.shards) AddPickup(s.x, s.y, false);
        foreach (var h in Def.hearts) AddPickup(h.x, h.y, true);
    }

    void AddPickup(float xPx, float yPx, bool heart)
    {
        var p = new Pickup { x = xPx * PX, y = yPx * PX, isHeart = heart };
        p.go = new GameObject(heart ? "Heart" : "Shard");
        p.go.transform.SetParent(levelRoot.transform, false);
        p.go.transform.position = new Vector3(p.x, p.y, 0f);
        p.sr = p.go.AddComponent<SpriteRenderer>();
        p.sr.sprite = SpriteBank.Full(heart ? "ui_heart" : "prop_shard_0", new Vector2(0.5f, 0.5f));
        p.sr.sortingOrder = 8;
        p.go.transform.localScale = new Vector3(0.9f, 0.9f, 1f);
        pickups.Add(p);
    }

    // ================= 循环 =================
    void Update()
    {
        float dt = Mathf.Min(Time.deltaTime, 0.05f);
        time += dt;

        if (state == GameState.Play || state == GameState.Transition)
        {
            player.Update(dt, this);
            for (int i = enemies.Count - 1; i >= 0; i--)
            {
                enemies[i].Update(dt, this);
                if (enemies[i].dead && enemies[i].deadT <= 0f) enemies.RemoveAt(i);
            }
            UpdatePickups(dt);
        }

        if (state == GameState.Transition)
        {
            fade = Mathf.Min(1f, fade + dt * 1.6f);
            if (fade >= 1f && transTimer <= 0f)
            {
                transTimer = 0.35f;
            }
            if (transTimer > 0f)
            {
                transTimer -= dt;
                if (transTimer <= 0f)
                {
                    LoadLevel(1);
                    state = GameState.Play;
                    ShowToast("天坛 · 祈年殿在前方");
                }
            }
        }

        if (state == GameState.Dead)
        {
            deadTimer -= dt;
            if (deadTimer <= 0f)
            {
                player.hp = 5;
                player.Respawn(Checkpoint.x, Checkpoint.y);
                state = GameState.Play;
                ShowToast("重整衣冠 · 再来");
            }
        }

        if (toastTimer > 0f) toastTimer -= dt;
        if (shake > 0f) shake = Mathf.Max(0f, shake - dt * 2.2f);

        UpdateCamera(dt);
        UpdateClouds(dt);

        if (princessSprite != null && princessFrames != null)
            princessSprite.sprite = princessFrames[Mathf.FloorToInt(time * 2f) % 2];
    }

    void UpdateCamera(float dt)
    {
        float target = Mathf.Clamp(player.x - VIEW_W * 0.42f + player.facing * 1.6f, 0f, Def.width * PX - VIEW_W);
        camX = Mathf.Lerp(camX, target, 1f - Mathf.Pow(0.001f, dt));
        float sx = shake > 0.02f ? Random.Range(-1f, 1f) * shake * 0.35f : 0f;
        float sy = shake > 0.02f ? Random.Range(-1f, 1f) * shake * 0.35f : 0f;
        cam.transform.position = new Vector3(camX + sx, VIEW_H * 0.5f + sy, -10f);
    }

    void UpdateClouds(float dt)
    {
        cloudT += dt;
        foreach (var c in clouds)
        {
            var p = c.transform.position;
            p.x -= dt * 0.25f;
            if (p.x < camX - 8f) p.x = camX + VIEW_W + 8f;
            c.transform.position = p;
        }
    }

    // ================= 玩法 =================
    public void UpdatePickups(float dt)
    {
        var pb = player.Box;
        foreach (var p in pickups)
        {
            if (p.got) continue;
            p.phase += dt * 3f;
            p.go.transform.position = new Vector3(p.x, p.y + Mathf.Sin(p.phase) * 0.12f, 0f);
            var box = new Rect(p.x - 0.5f, p.y - 0.6f, 1f, 1.2f);
            if (!pb.Overlaps(box)) continue;

            p.got = true;
            p.go.SetActive(false);
            if (p.isHeart)
            {
                player.hp = Mathf.Min(5, player.hp + 1);
                ShowToast("拾得金创药 +1");
            }
            else
            {
                shards++;
                ShowToast("凤钗碎片 " + shards + " / " + shardTotal);
            }
            Sfx.Pickup();
        }

        // 检查点
        if (player.x > Def.checkpoint.x * PX && Checkpoint.x < Def.checkpoint.x * PX)
        {
            Checkpoint = new Vector2(Def.checkpoint.x * PX, Def.checkpoint.y * PX);
            ShowToast("已记下足迹");
        }

        // 宫门
        if (Def.hasGate && Mathf.Abs(player.x - Def.gateX * PX) < 2.2f)
        {
            if (shards >= shardTotal)
            {
                if (state == GameState.Play)
                {
                    state = GameState.Transition;
                    fade = 0f;
                    Sfx.Gate();
                    ShowToast("宫门开启 · 前往天坛");
                }
            }
            else if (toastTimer <= 0f)
            {
                ShowToast("宫门未开 · 还差 " + (shardTotal - shards) + " 枚碎片");
            }
        }

        // 救出公主
        if (Def.hasPrincess && bossDead && Mathf.Abs(player.x - Def.princessX * PX) < 2.2f)
        {
            if (state == GameState.Play)
            {
                state = GameState.Ending;
                Sfx.Win();
            }
        }
    }

    public void TryHitEnemies(Rect hb)
    {
        foreach (var e in enemies)
        {
            if (e.dead || e.lastHitId == attackId) continue;
            if (!hb.Overlaps(e.Box)) continue;
            e.lastHitId = attackId;
            e.Hit(1, player.facing);
            Sfx.Hit();
            shake = 0.6f;
            if (e.dead && e.isBoss)
            {
                bossDead = true;
                shake = 2.4f;
                Sfx.Gate();
                ShowToast("锦衣卫统领已退却");
            }
        }
    }

    public void HurtPlayer(int dmg, int dir, bool silent = false)
    {
        if (player.invuln > 0f && !silent) return;
        player.hp -= dmg;
        player.invuln = 1.1f;
        shake = 1.1f;
        Sfx.Hurt();
        if (!silent)
        {
            player.vx = dir != 0 ? dir * 10f : (player.facing > 0 ? -10f : 10f);
            player.vy = 12f;
        }
        if (player.hp <= 0)
        {
            player.hp = 0;
            state = GameState.Dead;
            deadTimer = 1.4f;
        }
    }

    public void SpawnDust(float x, float y, int n)
    {
        // 原型阶段省略粒子，仅保留音效与相机反馈
    }

    public void ShowToast(string text)
    {
        toastText = text;
        toastTimer = 1.9f;
    }

    public void StartGame()
    {
        LoadLevel(0);
        state = GameState.Play;
    }

    public void Restart()
    {
        LoadLevel(0);
        state = GameState.Play;
    }
}
