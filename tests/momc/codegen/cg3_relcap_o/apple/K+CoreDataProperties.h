//
//  K+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "K+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface K (CoreDataProperties)

+ (NSFetchRequest<K *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) NSSet<K *> *items;
@property (nullable, nonatomic, retain) NSSet<K *> *_under;
@property (nullable, nonatomic, retain) NSSet<K *> *ID;
@property (nullable, nonatomic, retain) NSSet<K *> *x;
@property (nullable, nonatomic, retain) NSSet<K *> *aB;
@property (nullable, nonatomic, retain) NSSet<K *> *my_rel;
@property (nullable, nonatomic, retain) NSSet<K *> *URL;
@property (nullable, nonatomic, retain) NSSet<K *> *i18n;
@property (nullable, nonatomic, retain) NSSet<K *> *Upper;
@property (nullable, nonatomic, retain) NSSet<K *> *ñame;

@end

@interface K (CoreDataGeneratedAccessors)

- (void)addItemsObject:(K *)value;
- (void)removeItemsObject:(K *)value;
- (void)addItems:(NSSet<K *> *)values;
- (void)removeItems:(NSSet<K *> *)values;

- (void)add_underObject:(K *)value;
- (void)remove_underObject:(K *)value;
- (void)add_under:(NSSet<K *> *)values;
- (void)remove_under:(NSSet<K *> *)values;

- (void)addIDObject:(K *)value;
- (void)removeIDObject:(K *)value;
- (void)addID:(NSSet<K *> *)values;
- (void)removeID:(NSSet<K *> *)values;

- (void)addXObject:(K *)value;
- (void)removeXObject:(K *)value;
- (void)addX:(NSSet<K *> *)values;
- (void)removeX:(NSSet<K *> *)values;

- (void)addABObject:(K *)value;
- (void)removeABObject:(K *)value;
- (void)addAB:(NSSet<K *> *)values;
- (void)removeAB:(NSSet<K *> *)values;

- (void)addMy_relObject:(K *)value;
- (void)removeMy_relObject:(K *)value;
- (void)addMy_rel:(NSSet<K *> *)values;
- (void)removeMy_rel:(NSSet<K *> *)values;

- (void)addURLObject:(K *)value;
- (void)removeURLObject:(K *)value;
- (void)addURL:(NSSet<K *> *)values;
- (void)removeURL:(NSSet<K *> *)values;

- (void)addI18nObject:(K *)value;
- (void)removeI18nObject:(K *)value;
- (void)addI18n:(NSSet<K *> *)values;
- (void)removeI18n:(NSSet<K *> *)values;

- (void)addUpperObject:(K *)value;
- (void)removeUpperObject:(K *)value;
- (void)addUpper:(NSSet<K *> *)values;
- (void)removeUpper:(NSSet<K *> *)values;

- (void)addÑameObject:(K *)value;
- (void)removeÑameObject:(K *)value;
- (void)addÑame:(NSSet<K *> *)values;
- (void)removeÑame:(NSSet<K *> *)values;

@end

NS_ASSUME_NONNULL_END
