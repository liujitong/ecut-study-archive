package xyz.mlxkj.tlias.controller;


import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import xyz.mlxkj.tlias.pojo.*;
import xyz.mlxkj.tlias.service.ClazzService;

import java.util.List;

@RestController
@RequestMapping("/clazzs") //设置访问公共路径 /clazzs
public class ClazzController {
    @Autowired
    private ClazzService clazzService;
    private Logger log = LoggerFactory.getLogger(EmpController.class);
    /**
     * 分页查询
     * 请求路径 /clazzs
     * 请求方式 GET
     * @param clazzQueryParam (name,page,pageSize,begin,end)
     * @return Result
     */
    @GetMapping
    public Result page(ClazzQueryParam clazzQueryParam){
        log.info("班级列表数据的条件分页查询,参数:{}",clazzQueryParam);
        //想要查询的结果 PageResult(当前页数据列表rows，总记录数total)
        PageResult pageResult = clazzService.page(clazzQueryParam);
        log.info("班级列表数据的条件分页查询,结果:{}",pageResult);
        //将查询结果封装成一个对象
        return Result.success(pageResult);
    }
    @PostMapping
    public Result save(@RequestBody Clazz clazz){
        log.info("新增班级：{}",clazz);
        clazzService.save(clazz);
        return Result.success();
    }
    /**
     * 根据id查询班级
     * 请求路径 /clazzs/{id}
     * 请求方式 GET
     */
    @GetMapping("/{id}")
    public Result getById(@PathVariable Integer id){
        log.info("根据id查询班级：{}",id);
        Clazz clazz = clazzService.getById(id);
        return Result.success(clazz);
    }
    /**
     * 修改班级信息
     */
    @PutMapping
    public Result update(@RequestBody Clazz clazz){
        log.info("修改班级信息：{}",clazz);
        clazzService.update(clazz);
        return Result.success();
    }
    /**
     * 删除班级
     */
    @DeleteMapping("/{id}")
    public Result delete(@PathVariable Integer id){
        log.info("删除班级：{}",id);
        //删除班级
        return clazzService.delete(id);
    }
    /**
     * 查询所有班级信息
     *
     */
    @GetMapping("/list")
    public Result list(){
        log.info("查询所有班级信息");
        return Result.success(clazzService.list());
    }
}
