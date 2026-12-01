//
//  Kid+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Kid+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Kid (CoreDataProperties)

+ (NSFetchRequest<Kid *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *s;
@property (nullable, nonatomic, copy) NSString *so;
@property (nonatomic) int16_t i16;
@property (nullable, nonatomic, copy) NSNumber *i32;
@property (nonatomic) int64_t i64;
@property (nonatomic) float f;
@property (nonatomic) double d;
@property (nonatomic) BOOL b;
@property (nonatomic) BOOL bn;
@property (nullable, nonatomic, copy) NSDecimalNumber *dec;
@property (nullable, nonatomic, copy) NSDate *dat;
@property (nullable, nonatomic, retain) NSData *bin;
@property (nullable, nonatomic, copy) NSURL *url;
@property (nullable, nonatomic, retain) NSObject *tr;
@property (nullable, nonatomic, retain) [String] *tr2;
@property (nullable, nonatomic, retain) UIColor *tr3;
@property (nullable, nonatomic, retain) NSArray *tr4;
@property (nullable, nonatomic, copy) NSString *Cap;
@property (nullable, nonatomic, copy) NSString *URL;
@property (nullable, nonatomic, copy) NSString *x_y;
@property (nullable, nonatomic, copy) NSString *class_;
@property (nullable, nonatomic, retain) Base *parent;
@property (nullable, nonatomic, retain) NSSet<Pet *> *pets;
@property (nullable, nonatomic, retain) NSOrderedSet<Pet *> *ordered;
@property (nullable, nonatomic, retain) NSSet<Pet *> *reqmany;
@property (nullable, nonatomic, retain) Cat *cat;
@property (nullable, nonatomic, retain) Man *man;

@end

@interface Kid (CoreDataGeneratedAccessors)

- (void)addPetsObject:(Pet *)value;
- (void)removePetsObject:(Pet *)value;
- (void)addPets:(NSSet<Pet *> *)values;
- (void)removePets:(NSSet<Pet *> *)values;

- (void)insertObject:(Pet *)value inOrderedAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderedAtIndex:(NSUInteger)idx;
- (void)insertOrdered:(NSArray<Pet *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderedAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderedAtIndex:(NSUInteger)idx withObject:(Pet *)value;
- (void)replaceOrderedAtIndexes:(NSIndexSet *)indexes withOrdered:(NSArray<Pet *> *)values;
- (void)addOrderedObject:(Pet *)value;
- (void)removeOrderedObject:(Pet *)value;
- (void)addOrdered:(NSOrderedSet<Pet *> *)values;
- (void)removeOrdered:(NSOrderedSet<Pet *> *)values;

- (void)addReqmanyObject:(Pet *)value;
- (void)removeReqmanyObject:(Pet *)value;
- (void)addReqmany:(NSSet<Pet *> *)values;
- (void)removeReqmany:(NSSet<Pet *> *)values;

@end

NS_ASSUME_NONNULL_END
