using UnityEngine;

/// <summary>锦衣卫 / 统领：巡逻、追击、接触伤害。</summary>
public class EnemyCtl
{
    public float x, y;
    public float patrolA, patrolB;
    public int dir = 1;
    public bool isBoss, dead;
    public int hp, maxHp;
    public int damage;
    public float flash, hurtT, deadT, animT, hurtDir;
    public int lastHitId = -1;
    public float spawnX;
    public float W, H;

    GameObject go;
    SpriteRenderer sr;
    Sprite[] frames;

    public Rect Box => new Rect(x - W * 0.5f, y - H, W, H);

    public void Init(Transform parent, bool boss, float px, float a, float b)
    {
        isBoss = boss;
        spawnX = px;
        x = px; y = Levels.GROUND / 16f;
        patrolA = a; patrolB = b;
        W = boss ? 1.875f : 1.125f;
        H = boss ? 2.75f : 1.875f;
        hp = maxHp = boss ? 10 : 2;
        damage = boss ? 2 : 1;
        dir = -1;

        go = new GameObject(boss ? "Boss" : "Guard");
        go.transform.SetParent(parent, false);
        sr = go.AddComponent<SpriteRenderer>();
        frames = boss
            ? SpriteBank.Sheet("boss", 48, 56, 6, new Vector2(0.5f, 0f))
            : SpriteBank.Sheet("guard", 32, 34, 6, new Vector2(0.5f, 0f));
        sr.sprite = frames[0];
        sr.sortingOrder = boss ? 13 : 11;
    }

    public void Update(float dt, GameManager gm)
    {
        if (dead)
        {
            deadT -= dt;
            if (deadT <= 0f) go.SetActive(false);
            else sr.color = new Color(1f, 1f, 1f, Mathf.Clamp01(deadT / 0.5f));
            return;
        }

        if (flash > 0f) flash -= dt;
        animT += dt;

        float px = gm.player.x;
        float dx = px - x;
        float dist = Mathf.Abs(dx);
        float chaseRange = isBoss ? 12.5f : 8.1f;

        if (hurtT > 0f)
        {
            hurtT -= dt;
            x += hurtDir * 7f * dt;
        }
        else if (dist < chaseRange)
        {
            dir = dx > 0f ? 1 : -1;
            x += dir * (isBoss ? 3.2f : 3.6f) * dt;
        }
        else
        {
            x += dir * (isBoss ? 2.2f : 2.4f) * dt;
            if (x < patrolA / 16f) { x = patrolA / 16f; dir = 1; }
            if (x > patrolB / 16f) { x = patrolB / 16f; dir = -1; }
        }

        x = Mathf.Clamp(x, patrolA / 16f - 2.5f, patrolB / 16f + 2.5f);

        // 接触伤害
        if (Box.Overlaps(gm.player.Box))
            gm.HurtPlayer(damage, dx > 0f ? -1 : 1);

        go.transform.position = new Vector3(x, y, 0f);
        int idx = Mathf.FloorToInt(animT * 6f) % 4;
        sr.sprite = frames[idx];
        sr.flipX = dir < 0;
        sr.color = flash > 0f ? new Color(1f, 0.55f, 0.55f) : Color.white;
    }

    public void Hit(int dmg, int fromDir)
    {
        hp -= dmg;
        flash = 0.14f;
        hurtT = 0.2f;
        hurtDir = fromDir;
        if (hp <= 0) Kill();
    }

    public void Kill()
    {
        dead = true;
        deadT = 0.5f;
    }
}
