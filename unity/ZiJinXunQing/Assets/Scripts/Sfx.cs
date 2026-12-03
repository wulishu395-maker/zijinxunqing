using UnityEngine;

/// <summary>极简程序化音效（不依赖任何音频文件）。</summary>
public static class Sfx
{
    static AudioSource src;
    static AudioClip jump, slash, hit, hurt, pickup, gate, win;

    public static void Init(AudioSource s)
    {
        src = s;
        jump = Tone("jump", 520f, 0.12f, 0.35f, 260f);
        slash = Noise("slash", 0.1f, 0.35f);
        hit = Tone("hit", 180f, 0.1f, 0.4f, -80f);
        hurt = Tone("hurt", 220f, 0.22f, 0.4f, -120f);
        pickup = Tone("pickup", 880f, 0.12f, 0.3f, 400f);
        gate = Tone("gate", 160f, 0.6f, 0.35f, 60f);
        win = Tone("win", 660f, 0.7f, 0.3f, 340f);
    }

    static AudioClip Tone(string name, float freq, float dur, float vol, float slide)
    {
        int rate = 44100;
        int n = Mathf.Max(1, (int)(rate * dur));
        var data = new float[n];
        for (int i = 0; i < n; i++)
        {
            float t = (float)i / rate;
            float f = freq + slide * (t / dur);
            float env = Mathf.Clamp01(1f - t / dur);
            data[i] = Mathf.Sin(2f * Mathf.PI * f * t) * env * vol;
        }
        var clip = AudioClip.Create(name, n, 1, rate, false);
        clip.SetData(data, 0);
        return clip;
    }

    static AudioClip Noise(string name, float dur, float vol)
    {
        int rate = 44100;
        int n = Mathf.Max(1, (int)(rate * dur));
        var data = new float[n];
        for (int i = 0; i < n; i++)
        {
            float t = (float)i / rate;
            float env = Mathf.Clamp01(1f - t / dur);
            data[i] = (Random.value * 2f - 1f) * env * vol;
        }
        var clip = AudioClip.Create(name, n, 1, rate, false);
        clip.SetData(data, 0);
        return clip;
    }

    public static void Play(AudioClip c, float v = 0.7f)
    {
        if (src != null && c != null) src.PlayOneShot(c, v);
    }

    public static void Jump() { Play(jump); }
    public static void Slash() { Play(slash); }
    public static void Hit() { Play(hit); }
    public static void Hurt() { Play(hurt); }
    public static void Pickup() { Play(pickup); }
    public static void Gate() { Play(gate); }
    public static void Win() { Play(win); }
}
