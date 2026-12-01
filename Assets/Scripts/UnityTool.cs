using System.Collections;
using UnityEngine;
// 工具类:通过 Instance 属性提供一个延迟创建并重复使用的实例
// 注意:当前没有私有构造函数,因此其他代码仍可直接 new UnityTool()
public class  UnityTool
{
    // 声明一个静态字段,一个变量,用来存放UnityTool创建出来的对象实例(static说明字段属于类本身,不属于某个对象)
    private static UnityTool instance;  // 
    // 对外提供单例入口,其他代码通过它取得工具对象(UnityTool.Instance)
    public static UnityTool Instance                                    // 属性
    // 属性的读取部分,代码读取UnityTool.Instance时,会执行get里面的内容
    {                                                                   // 这是属性体的开始;当前这种属性语法需要用花括号包住 get 访问器
        // 如果是第一次访问,实例不存在,创建一个对象保存在instance中,返回对象instance(第一次使用时再创建)
        get                                                                         
        {                                                               // get 代码块的开始
            if (instance == null)
            {
                instance = new UnityTool();
            }
            return instance;
        }
    }
    // 声明一个公开的泛型方法,按照名字查找组件,参数Game.. 从哪个GameObject开始找,参数str... 要查的物体名称
    public T GetComponentFromChildren<T>(GameObject obj,string name)
    {
        // Transform是Unity里"管物体位置,旋转,缩放,父子关系"的必备组件类型,每个GameObject都有且仅有一个
        // 遍历obj的Transform层级(obj自己,它的子物体,更深层的后代物体)
        // GetComponentsInChildren<Transform>() 会返回一组 Transform,foreach 则逐个取出来,暂时命名为 t
        foreach(Transform t in obj.GetComponentsInChildren<Transform>())
        {
            // 检查名字是否一样
            if(t.name == name)
            {
                // 检查这个物体上是否有类型为T的组件,如果有则进入if语句
                if (t.GetComponent<T>() != null)
                {
                    // 返回组件,且立即结束整个方法
                    return t.GetComponent<T>();
                }
            }
        }
        // 没有找到返回查询类型的默认值(Unity组件的默认值通常是null)
        return default;
    }
}

// 这个是工具类,没有继承MonoBehaviour,没有生命周期
// Instance提供共享的工具对象,GetComponentFromChildren<T>负责按"名称 + 组件类型"在物体层级中查找组件
// 这里并没有写构造函数,C#会使用默认构造函数,其他代码理论上仍然可以直接 new UnityTool()
// 所以这是项目约定上的“单例入口”,但没有完全禁止创建额外实例,若要严格保证只能创建一个,通常会把构造函数设为 private
// GetComponentsInChildren<Transform>() 默认不包含未激活的子物体
// 如果将来要搜索未激活物体,需要使用带 includeInactive 参数的重载