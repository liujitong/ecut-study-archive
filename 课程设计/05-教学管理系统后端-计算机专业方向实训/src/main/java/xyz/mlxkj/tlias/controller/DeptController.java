package xyz.mlxkj.tlias.controller;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import xyz.mlxkj.tlias.pojo.Dept;
import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.service.DeptService;

import java.util.List;

/**
 * 部门管理控制器
 */
@RestController
@RequestMapping("/depts")//设置访问公共路径 /depts
public class DeptController {


    //请帮我生成一个日志对象
    private static final Logger log = LoggerFactory.getLogger(DeptController.class);

    @Autowired  //自动装配
    private DeptService deptService;

    /**
     * 查询所有部门
     *   请求路径 /depts
     *   请求方式 get ---@GetMapping 处理get 请求
     *   请求参数 无
     *   返回值 符合规范--Result --data属性值 ---List<Dept>
     */
    @GetMapping
    public Result findAll(){
        log.info("查询所有部门信息");//日志记录
        List<Dept> list = deptService.findAll();
        log.info("查询所有部门信息完成");
        return Result.success(list);
    }
    /**
     * 根据id查询部门信息
     * 请求路径 /depts/{id}
     * 请求方式 GET
     * 返回值  Result
     */
    @GetMapping("/{id}")
    public Result findById(@PathVariable Integer id){
        log.info("根据id查询部门信息id为："+id);
        Dept dept = deptService.getById(id);
        log.info("根据id查询部门信息完成");
        return Result.success(dept);
    }
    /**
     * 根据部门id删除部门信息
     * 请求方式delete
     * 请求路径 /depts
     * 请求参数 id  普通参数 ?后面的参数
     */
    @DeleteMapping
    public Result delete(Integer id){
        log.info("根据id删除部门信息");
        return deptService.deleteById(id);
    }
    /**
     * 添加部门
     * 请求方式 POST
     * 请求路径 /depts
     * 请求参数 RequestBody ---> Dept
     * 返回响应 Result
     */
    @PostMapping
    public Result add(@RequestBody Dept dept){
        log.info("添加部门信息,dept{}",dept);
        deptService.add(dept);
        log.info("添加部门信息完成");
        return Result.success();
    }
    /**
     * 修改部门信息
     * 请求方式 PUT
     * 请求路径 /depts
     * 请求参数 RequestBody ---> Dept
     * 返回响应 Result
     */
    @PutMapping
    public Result update(@RequestBody Dept dept){
        log.info("修改部门信息,dept{}",dept);
        deptService.update(dept);
        return Result.success();
    }

}
