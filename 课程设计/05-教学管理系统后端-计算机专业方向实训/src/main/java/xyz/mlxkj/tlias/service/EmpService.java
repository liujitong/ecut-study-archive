package xyz.mlxkj.tlias.service;

import org.springframework.transaction.annotation.Transactional;
import xyz.mlxkj.tlias.pojo.Emp;
import xyz.mlxkj.tlias.pojo.EmpQueryParam;
import xyz.mlxkj.tlias.pojo.LoginInfo;
import xyz.mlxkj.tlias.pojo.PageResult;

import java.util.List;

public interface EmpService {
    PageResult page(EmpQueryParam empQueryParam);

    void save(Emp emp);

    @Transactional
    void deleteByIds(List<Integer> ids);

    Emp getById(Integer id);

    void update(Emp emp);

    List<Emp> list();

    LoginInfo login(Emp emp);
}