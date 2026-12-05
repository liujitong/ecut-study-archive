package xyz.mlxkj.tlias.controller;

import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.web.bind.annotation.*;
import xyz.mlxkj.tlias.pojo.Emp;
import xyz.mlxkj.tlias.pojo.EmpQueryParam;
import xyz.mlxkj.tlias.pojo.PageResult;
import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.service.EmpService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Arrays;
import java.util.List;

@RestController
@RequestMapping("/emps")
public class EmpController {

    private Logger log = LoggerFactory.getLogger(EmpController.class);

    @Autowired
    private EmpService empService;

    /**
     * 分页查询员工数据
     * 请求路径 /emps
     * 请求方式 GET
     * 请求参数 /emps?name=张&gender=1&begin=2007-09-01&end=2022-09-01&page=1&pageSize=10
     */
    @GetMapping
    public Result page(EmpQueryParam empQueryParam){
        log.info("员工列表数据的条件分页查询,参数:{}",empQueryParam);
        //想要查询的结果 PageResult(当前页数据列表rows，总记录数total)
        PageResult pageResult = empService.page(empQueryParam);
        log.info("员工列表数据的条件分页查询,结果:{}",pageResult);
        return Result.success(pageResult);
    }
    /**
     * 添加员工及员工的工作经历 到数据库
     *   请求方式 post
     *   请求路径 /emps
     *   请求参数 json数据封装成 对象  要求  json的键和 对象的属性名一致
     *           员工基本信息  员工工作经历列表
     */
    @PostMapping
    public Result save(@RequestBody Emp emp){
        log.info("新增员工：{}",emp);
        empService.save(emp);
        return Result.success();
    }
    /**
     * 批量删除员工
     */
    @DeleteMapping
    public Result delete(@RequestParam List<Integer> ids){
        log.info("批量删除员工: ids={} ", ids);
        empService.deleteByIds(ids);
        return Result.success();
    }
    /**
     * 根据ID查询员工信息
     * 请求路径 /emps/{id}
     * 请求方式 GET
     * 请求参数 id
     * 返回值 Result
     */
    @GetMapping("/{id}")
    public Result getById(@PathVariable Integer id){
        log.info("根据ID查询员工信息: id={}", id);
        Emp emp = empService.getById(id);
        return Result.success(emp);
    }
    /**
     * 更新员工信息
     * @param emp
     * @return Result
     */
    @PutMapping
    public Result update(@RequestBody Emp emp){
        log.info("修改员工信息, {}", emp);
        empService.update(emp);
        return Result.success();
    }
    /**
     * 查询所有员工信息
     *
     */
    @GetMapping("/list")
    public Result list(){
        log.info("查询所有员工信息");
        List<Emp> empList = empService.list();
        return Result.success(empList);
    }


}