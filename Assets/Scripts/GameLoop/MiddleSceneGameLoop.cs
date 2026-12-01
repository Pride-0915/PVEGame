using System.Collections;
using UnityEngine;
// 引入MiddleScene命名空间,让下面代码可以直接使用其中的Facade类型
using MiddleScene;

public class MiddleSceneGameLoop : MonoBehaviour
{
    // 声明一个公开字段,用来保存 Facade 对象
    public Facade facade;
    // Start() 会在脚本所在的 GameObject 激活且组件启用后,第一次 Update() 之前调用一次
    private void Start()
    {
        facade = new Facade();
    }
    // Update() 会在 GameObject 激活且组件启用时，通常每帧调用
    // 帧率越高,调用频率通常越高;所以 Update() 适合放需要每帧检查的逻辑
    private void Update()
    {
        facade.GameUpdate();
    }

}

// 场景开始运行的时候创建Facade,每帧调用Facade.GameUpdate(),让后续游戏逻辑更新
// 声明一个公开的 MiddleSceneGameLoop 类,并让它继承 Unity 的 MonoBehaviour
// MonoBehaviour 是编写可挂到 GameObject 上,使用 Unity 生命周期的脚本时常用的基类
// 因此它是一个 Unity 组件,可以挂到场景中的 GameObject 上,并接收 Unity 生命周期回调
// MiddleScene.unity 场景中就有一个叫 GameLoop 的物体,通常会把这个脚本挂在那里
// MiddleScene 场景中的 GameLoop 物体已挂载这个脚本

// Unity 自动调用 MiddleSceneGameLoop.Start()
// → 创建 MiddleScene.Facade
// → Unity 每帧调用 MiddleSceneGameLoop.Update()
// → facade.GameUpdate()
// → AbstractFacade.GameUpdate()
// → MiddleScene.Facade.OnUpdate()
// → 初始化并更新 PlayerController
// → PlayerController 更新玩家与状态机