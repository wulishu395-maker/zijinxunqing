using UnityEngine;

/// <summary>HUD / 标题 / 结局：用预渲染的中文贴图画，避开 Unity 默认字体缺字形的问题。</summary>
public class GameHUD : MonoBehaviour
{
    GameManager gm;
    Texture2D heart, heartEmpty, shardIcon;
    Texture2D title, sub, story, start, hint, ch1, obj1, ch2, obj2, locked, open, endTitle, endText, again;
    Texture2D heroPortrait, princessPortrait, cp;
    GUIStyle numStyle;
    float s = 1f;

    void Start()
    {
        heart = SpriteBank.Tex("ui_heart");
        heartEmpty = SpriteBank.Tex("ui_heart_empty");
        shardIcon = SpriteBank.Tex("prop_shard_0");
        title = SpriteBank.Tex("ui/ui_title");
        sub = SpriteBank.Tex("ui/ui_sub");
        story = SpriteBank.Tex("ui/ui_story");
        start = SpriteBank.Tex("ui/ui_start");
        hint = SpriteBank.Tex("ui/ui_hint");
        ch1 = SpriteBank.Tex("ui/ui_ch1");
        obj1 = SpriteBank.Tex("ui/ui_obj1");
        ch2 = SpriteBank.Tex("ui/ui_ch2");
        obj2 = SpriteBank.Tex("ui/ui_obj2");
        locked = SpriteBank.Tex("ui/ui_locked");
        open = SpriteBank.Tex("ui/ui_open");
        endTitle = SpriteBank.Tex("ui/ui_end_title");
        endText = SpriteBank.Tex("ui/ui_end_text");
        again = SpriteBank.Tex("ui/ui_again");
        heroPortrait = SpriteBank.Tex("hero_portrait");
        princessPortrait = SpriteBank.Tex("princess_portrait");
        cp = SpriteBank.Tex("ui/ui_cp");

        numStyle = new GUIStyle(GUI.skin.label);
        numStyle.fontSize = 14;
        numStyle.normal.textColor = new Color(0.96f, 0.88f, 0.7f);
        numStyle.alignment = TextAnchor.MiddleLeft;
    }

    void OnGUI()
    {
        if (gm == null) gm = GameManager.I;
        if (gm == null) return;

        s = Mathf.Min(Screen.width / 480f, Screen.height / 270f);
        float ox = (Screen.width - 480f * s) * 0.5f;
        float oy = (Screen.height - 270f * s) * 0.5f;
        GUI.matrix = Matrix4x4.TRS(new Vector3(ox, oy, 0f), Quaternion.identity, new Vector3(s, s, 1f));

        if (gm.state == GameState.Title) DrawTitle();
        else if (gm.state == GameState.Ending) DrawEnding();
        else DrawHud();

        if (gm.state == GameState.Transition || gm.state == GameState.Dead)
        {
            float a = gm.state == GameState.Dead ? 0.35f : gm.fade;
            var old = GUI.color;
            GUI.color = new Color(0.04f, 0.03f, 0.04f, a);
            GUI.DrawTexture(new Rect(0, 0, 480, 270), Texture2D.whiteTexture);
            GUI.color = old;
        }
    }

    static void Img(Texture2D t, float x, float y, float h)
    {
        if (t == null) return;
        float w = h * t.width / (float)t.height;
        GUI.DrawTexture(new Rect(x, y, w, h), t, ScaleMode.ScaleToFit);
    }

    static void ImgW(Texture2D t, float x, float y, float w)
    {
        if (t == null) return;
        float h = w * t.height / (float)t.width;
        GUI.DrawTexture(new Rect(x, y, w, h), t, ScaleMode.ScaleToFit);
    }

    void DrawHud()
    {
        // 生命
        for (int i = 0; i < 5; i++)
            GUI.DrawTexture(new Rect(14 + i * 14, 12, 12, 11), i < gm.player.hp ? heart : heartEmpty);

        // 章节 / 目标
        if (gm.Def != null)
        {
            var c = gm.Def.hasPrincess ? ch2 : ch1;
            var o = gm.Def.hasPrincess ? obj2 : obj1;
            if (c != null)
            {
                float w = 120f;
                float h = w * c.height / (float)c.width;
                GUI.DrawTexture(new Rect((480 - w) * 0.5f, 8, w, h), c, ScaleMode.ScaleToFit);
            }
            if (o != null)
            {
                float w = 150f;
                float h = w * o.height / (float)o.width;
                GUI.DrawTexture(new Rect((480 - w) * 0.5f, 8 + 22, w, h), o, ScaleMode.ScaleToFit);
            }

            // 碎片计数
            if (gm.shardTotal > 0)
            {
                GUI.DrawTexture(new Rect(430, 14, 14, 14), shardIcon);
                GUI.Label(new Rect(446, 12, 40, 18), gm.shards + "/" + gm.shardTotal, numStyle);
            }
        }

        // 提示条
        if (gm.toastTimer > 0f)
        {
            var t = gm.toastText.Contains("宫门未开") ? locked : (gm.toastText.Contains("宫门开启") ? open : cp);
            if (t != null)
            {
                float w = 6f * t.width / (float)t.height;
                GUI.color = new Color(1, 1, 1, Mathf.Clamp01(gm.toastTimer * 2f));
                GUI.DrawTexture(new Rect((480 - w) * 0.5f, 40, w, 6), t, ScaleMode.ScaleToFit);
                GUI.color = Color.white;
            }
        }

        // 操作提示
        if (hint != null)
        {
            float w = 150f;
            float h = w * hint.height / (float)hint.width;
            GUI.color = new Color(1, 1, 1, 0.8f);
            GUI.DrawTexture(new Rect(14, 246, w, h), hint, ScaleMode.ScaleToFit);
            GUI.color = Color.white;
        }
    }

    void DrawTitle()
    {
        GUI.DrawTexture(new Rect(0, 0, 480, 270), Texture2D.whiteTexture, ScaleMode.StretchToFill,
            true, 0, new Color(0.04f, 0.03f, 0.04f, 0.86f), 0, 0);

        if (heroPortrait != null)
        {
            float h = 250f;
            float w = h * heroPortrait.width / (float)heroPortrait.height;
            GUI.DrawTexture(new Rect(480 - w - 6, 270 - h, w, h), heroPortrait, ScaleMode.ScaleToFit);
        }

        ImgW(sub, 30, 42, 110);
        ImgW(title, 26, 58, 200);
        ImgW(story, 32, 128, 210);

        var r = new Rect(32, 208, 96, 26);
        if (GUI.Button(r, GUIContent.none, GUIStyle.none)) gm.StartGame();
        GUI.DrawTexture(r, start, ScaleMode.ScaleToFit);
        ImgW(hint, 32, 240, 150);

        if (Event.current.type == EventType.KeyDown && (Event.current.keyCode == KeyCode.Return || Event.current.keyCode == KeyCode.Space))
            gm.StartGame();
    }

    void DrawEnding()
    {
        GUI.DrawTexture(new Rect(0, 0, 480, 270), Texture2D.whiteTexture, ScaleMode.StretchToFill,
            true, 0, new Color(0.04f, 0.03f, 0.04f, 0.9f), 0, 0);

        if (princessPortrait != null)
        {
            float h = 248f;
            float w = h * princessPortrait.width / (float)princessPortrait.height;
            GUI.DrawTexture(new Rect(8, 270 - h, w, h), princessPortrait, ScaleMode.ScaleToFit);
        }

        ImgW(endTitle, 220, 52, 150);
        ImgW(endText, 220, 104, 230);

        var r = new Rect(220, 196, 90, 26);
        if (GUI.Button(r, GUIContent.none, GUIStyle.none)) gm.Restart();
        GUI.DrawTexture(r, again, ScaleMode.ScaleToFit);
    }
}
