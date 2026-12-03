using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>菜单：紫禁寻卿 / 一键生成场景</summary>
public static class ProjectSetup
{
    [MenuItem("紫禁寻卿/生成并打开游戏场景")]
    public static void CreateScene()
    {
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

        var camGo = new GameObject("Main Camera");
        camGo.tag = "MainCamera";
        var cam = camGo.AddComponent<Camera>();
        cam.orthographic = true;
        cam.orthographicSize = 270f / 32f;
        cam.transform.position = new Vector3(0f, 8.4375f, -10f);
        camGo.AddComponent<AudioListener>();

        var root = new GameObject("ZiJinXunQing");
        root.AddComponent<GameManager>();

        Directory.CreateDirectory("Assets/Scenes");
        EditorSceneManager.SaveScene(scene, "Assets/Scenes/Game.unity");
        EditorBuildSettings.scenes = new[]
        {
            new EditorBuildSettingsScene("Assets/Scenes/Game.unity", true),
        };
        AssetDatabase.Refresh();
        Debug.Log("场景已生成：Assets/Scenes/Game.unity，按 Play 即可游玩。");
    }

    [MenuItem("紫禁寻卿/重新生成美术资源说明")]
    public static void About()
    {
        EditorUtility.DisplayDialog("紫禁寻卿",
            "所有像素素材位于 Assets/Resources/Art，可用 tools/gen_assets.py 重新生成。\n" +
            "角色换图：替换 hero.png（15 帧 × 32×32）后重新 Play 即可。", "好");
    }
}
