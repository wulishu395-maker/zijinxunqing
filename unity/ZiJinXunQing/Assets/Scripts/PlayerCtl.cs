using UnityEngine;

/// <summary>主角：自定义 AABB 物理（与网页版同一套手感），不依赖 Rigidbody。</summary>
public class PlayerCtl
{
    public const float W = 1f;      // 16px
    public const float H = 1.75f;   // 28px

    public float x, y, vx, vy;
    public int facing = 1;
    public bool onGround;
    public float coyote, invuln, attackT, animT, flashT;
    public int hp = 5;
    public bool attackActive;

    GameObject go;
    SpriteRenderer sr;
    Sprite[] frames;

    public Vector2 Pos => new Vector2(x, y);
    public Rect Box => new Rect(x - W * 0.5f, y - H, W, H);

    public void Init(Transform parent)
    {
        go = new GameObject("Player");
        go.transform.SetParent(parent, false);
        sr = go.AddComponent<SpriteRenderer>();
        frames = SpriteBank.Sheet("hero", 36, 48, 15, new Vector2(0.5f, 0f));
        sr.sortingOrder = 12;
        sr.sprite = frames[0];
    }

    public void Respawn(float px, float py)
    {
        x = px; y = py; vx = 0f; vy = 0f;
        invuln = 1.4f;
        attackT = 0f;
    }

    static bool Overlap(Rect a, Rect b)
    {
        return a.x < b.x + b.width && a.x + a.width > b.x &&
               a.y < b.y + b.height && a.y + a.height > b.y;
    }

    public void Update(float dt, GameManager gm)
    {
        // ---- 输入 ----
        float dir = 0f;
        if (Input.GetKey(KeyCode.A) || Input.GetKey(KeyCode.LeftArrow)) dir -= 1f;
        if (Input.GetKey(KeyCode.D) || Input.GetKey(KeyCode.RightArrow)) dir += 1f;
        if (attackT > 0f) dir *= 0.35f;

        if (dir != 0f)
        {
            vx += dir * 94f * dt;
            facing = dir > 0f ? 1 : -1;
            animT += dt * Mathf.Abs(vx) * 2.2f;
        }
        else
        {
            vx = Mathf.MoveTowards(vx, 0f, 62f * dt);
        }
        vx = Mathf.Clamp(vx, -10.3f, 10.3f);

        // ---- 跳跃 ----
        coyote -= dt;
        if (onGround) coyote = 0.1f;
        if ((Input.GetKeyDown(KeyCode.Space) || Input.GetKeyDown(KeyCode.W) || Input.GetKeyDown(KeyCode.UpArrow))
            && coyote > 0f && attackT <= 0f)
        {
            vy = 32.6f;
            coyote = 0f;
            Sfx.Jump();
            gm.SpawnDust(x, y, 4);
        }
        if (vy < -12f && !(Input.GetKey(KeyCode.Space) || Input.GetKey(KeyCode.W) || Input.GetKey(KeyCode.UpArrow)))
            vy = -12f;

        vy -= 126f * dt;
        vy = Mathf.Max(vy, -41f);

        // ---- 攻击 ----
        if ((Input.GetKeyDown(KeyCode.J) || Input.GetKeyDown(KeyCode.K)) && attackT <= 0f)
        {
            attackT = 0.34f;
            gm.attackId++;
            Sfx.Slash();
        }
        if (attackT > 0f)
        {
            attackT -= dt;
            float t = 0.34f - attackT;
            attackActive = t > 0.06f && t < 0.2f;
            if (attackActive)
            {
                var hb = new Rect(facing > 0 ? x + 0.12f : x - 1.9f, y - 1.9f, 1.75f, 1.65f);
                gm.TryHitEnemies(hb);
            }
        }
        else attackActive = false;

        // ---- 水平移动 ----
        x += vx * dt;
        foreach (var s in gm.Solids)
        {
            if (s.oneWay) continue;
            if (Overlap(Box, s.r))
            {
                if (vx > 0f) x = s.r.x - W * 0.5f;
                else if (vx < 0f) x = s.r.x + s.r.width + W * 0.5f;
                vx = 0f;
            }
        }

        // ---- 垂直移动 ----
        onGround = false;
        float prevY = y;
        y += vy * dt;
        foreach (var s in gm.Solids)
        {
            if (s.oneWay)
            {
                if (vy > 0f && prevY <= s.r.y + 0.12f && Overlap(Box, s.r))
                { y = s.r.y; vy = 0f; onGround = true; }
                continue;
            }
            if (Overlap(Box, s.r))
            {
                if (vy > 0f) { y = s.r.y; vy = 0f; onGround = true; }
                else if (vy < 0f) { y = s.r.y + s.r.height + H; vy = 0f; }
            }
        }

        // 掉入水中
        if (y < -0.5f)
        {
            gm.HurtPlayer(1, 0, true);
            Respawn(gm.Checkpoint.x, gm.Checkpoint.y);
        }

        x = Mathf.Clamp(x, 0.75f, gm.Def.width / 16f - 0.75f);

        if (invuln > 0f) invuln -= dt;
        if (flashT > 0f) flashT -= dt;

        // ---- 动画 ----
        int idx;
        if (attackT > 0f)
        {
            float t = 1f - attackT / 0.34f;
            idx = 12 + Mathf.Clamp(Mathf.FloorToInt(t * 3f), 0, 2);
        }
        else if (!onGround)
        {
            idx = vy > 0f ? 10 : 11;
        }
        else if (Mathf.Abs(vx) > 0.5f)
        {
            idx = 4 + (Mathf.FloorToInt(animT) % 4);
        }
        else
        {
            idx = Mathf.FloorToInt(Time.time * 6f) % 4;
        }

        go.transform.position = new Vector3(x, y, 0f);
        sr.sprite = frames[idx];
        sr.flipX = facing < 0;
        sr.color = invuln > 0f && Mathf.FloorToInt(Time.time * 20f) % 2 == 0
            ? new Color(1f, 1f, 1f, 0.5f) : Color.white;
    }
}
