package xyz.mlxkj.tlias.service;

import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.pojo.Clazz;
import xyz.mlxkj.tlias.pojo.ClazzQueryParam;
import xyz.mlxkj.tlias.pojo.PageResult;
import xyz.mlxkj.tlias.pojo.Result;

import java.util.List;

@Service
public interface ClazzService {
    PageResult page(ClazzQueryParam clazzQueryParam);

    void save(Clazz clazz);

    Clazz getById(Integer id);

    void update(Clazz clazz);

    Result delete(Integer id);

    List<Clazz> list();
}
