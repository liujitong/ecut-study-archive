package xyz.mlxkj.tlias.service.impl;


import com.github.pagehelper.Page;
import com.github.pagehelper.PageHelper;
import org.springframework.transaction.annotation.Transactional;
import xyz.mlxkj.tlias.mapper.EmpExprMapper;
import xyz.mlxkj.tlias.mapper.EmpMapper;

import xyz.mlxkj.tlias.pojo.*;
import xyz.mlxkj.tlias.service.EmpService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.utils.JwtUtils;


import java.time.LocalDateTime;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;


/**
 * 员工管理
 */
@Service
public class EmpServiceImpl implements EmpService {

    private static final org.slf4j.Logger log = org.slf4j.LoggerFactory.getLogger(EmpServiceImpl.class);

    @Autowired
    private EmpMapper empMapper;
    @Autowired
    private EmpExprMapper empExprMapper;

    /**
     * 分页查询--使用PageHelper插件来完成 分页查询
     * 先导入依赖 刷新
     *
     * @param empQueryParam
     * @return
     */
    @Override
    public PageResult page(EmpQueryParam empQueryParam) {
        //原始的方式 需要后端提供两个sql 一个是根据条件查询当前页数据   一个根据条件查询总记录数
        //使用插件 分页插件 分页的事情交给插件  条件查询的事情 自己来做
        //1:通过分页插件设置分页参数
        PageHelper.startPage(empQueryParam.getPage(), empQueryParam.getPageSize());//将分页的事情交给插件
        //2:我们来完成条件查询
        List<Emp> empList = empMapper.list(empQueryParam);
        //3:获取分页结果 --将查询结果转换成一个 封装总条数 当前列表的对象 Page--底层是一个List集合
        Page<Emp> page = (Page<Emp>) empList;
        //4:将查询结果转换成一个对象  PageResult
        // 我们其实想要的对象 PageResult  总条数,每页显示记录列表
        return new PageResult(page.getTotal(), page.getResult());
    }

    @Override
    public void save(Emp emp) {
        log.info("新增员工：{}", emp);
        //补全基础属性
        emp.setCreateTime(LocalDateTime.now());
        emp.setUpdateTime(LocalDateTime.now());
        log.info("新增前的员工ID{}", emp.getId());
        //保存员工
        empMapper.insert(emp);
        log.info("新增后的员工ID{}", emp.getId());
//        添加员工工作经历
        Integer empId = emp.getId();//获取到新增员工的ID
        //获取工作经历列表
        List<EmpExpr> exprList = emp.getExprList();
        if (exprList == null || exprList.size() == 0) {
            return;//不需要添加工作经历
        }
        //遍历给每一个 员工经历 添加员工id属性值
        for (EmpExpr expr : exprList) {
            expr.setEmpId(empId);
        }
        //  exprList 工作经历的集合 传递给了mapper 想让mapper实现批量添加
        empExprMapper.insertBatch(exprList);//  List<EmpExpr>
    }

    @Transactional
    @Override
    public void deleteByIds(List<Integer> ids) {
        log.info("Service批量删除员工: ids={} ", ids);

        //1. 根据ID批量删除员工基本信息
        empMapper.deleteByIds(ids);

        //2. 根据员工的ID批量删除员工的工作经历信息
        empExprMapper.deleteByEmpIds(ids);
    }

    @Override
    public Emp getById(Integer id) {
        log.info("查询基本信息id={}", id);
        //1:查询基本信息
        Emp emp = empMapper.getById(id);//查询 员工表
        //2:查询工作经历
        log.info("基本信息查询完毕，查询工作经历 id={}", id);
        Integer empId = emp.getId();
        List<EmpExpr> exprList = empExprMapper.getByEmpId(empId);
        //3: 将查询到工作经历设置到员工基本信息中
        emp.setExprList(exprList);
        return emp;
    }

    @Override
    @Transactional
    public void update(Emp emp) {
        //1:根据id更新员工基本信息
        emp.setUpdateTime(LocalDateTime.now());
        empMapper.updateById(emp);
        //2:根据员工id删除员工工作经历
        empExprMapper.deleteByEmpIds(Arrays.asList(emp.getId()));
        //将数据存到一个集合中
        //3:添加员工的工作经历----员工基本信息添加成功之后，emp的id已经生成了,默认情况下不会回显
        Integer empId = emp.getId();
        //获取工作经历列表
        List<EmpExpr> exprList = emp.getExprList();
        if (exprList == null || exprList.size() == 0) {
            return;//不需要添加工作经历
        }
        //遍历给每一个 员工经历 添加员工id属性值
        for (EmpExpr expr : exprList) {
            expr.setEmpId(empId);
        }
        //  exprList 工作经历的集合 传递给了mapper 想让mapper实现批量添加
        empExprMapper.insertBatch(exprList);//  List<EmpExpr>
    }

    @Override
    public List<Emp> list() {
        log.info("查询所有员工信息");
        //1:查询所有员工基本信息
        List<Emp> empList = empMapper.list(null);
        return empList;
    }

    @Override
    public LoginInfo login(Emp emp) {
        Emp empLogin = empMapper.getUsernameAndPassword(emp);
        if (empLogin != null) {
            //1. 生成JWT令牌
            Map<String, Object> dataMap = new HashMap<>();
            dataMap.put("id", empLogin.getId());
            dataMap.put("username", empLogin.getUsername());

            String jwt = JwtUtils.generateJwt(dataMap);
            LoginInfo loginInfo = new LoginInfo(empLogin.getId(), empLogin.getUsername(), empLogin.getName(), jwt);
            return loginInfo;
        }
        return null;
    }
}