//
//  T+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Foo
import my

public typealias TCoreDataPropertiesSet = NSSet

extension T {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<T> {
        return NSFetchRequest<T>(entityName: "T")
    }

    @NSManaged public var c0: NSString?
    @NSManaged public var c1: NSNumber?
    @NSManaged public var c2: NSDate?
    @NSManaged public var c3: NSData?
    @NSManaged public var c4: NSURL?
    @NSManaged public var c5: NSUUID?
    @NSManaged public var c6: NSDecimalNumber?
    @NSManaged public var c7: NSDictionary?
    @NSManaged public var c8: NSArray?
    @NSManaged public var c9: NSSet?
    @NSManaged public var c10: NSMutableArray?
    @NSManaged public var c11: NSMutableDictionary?
    @NSManaged public var c12: UIColor?
    @NSManaged public var c13: UIImage?
    @NSManaged public var c14: NSColor?
    @NSManaged public var c15: NSValue?
    @NSManaged public var c16: NSObject?
    @NSManaged public var c17: id?
    @NSManaged public var c18: Bar?
    @NSManaged public var c19: [String]?
    @NSManaged public var c20: [String: Any]?
    @NSManaged public var c21: Dictionary<String, Int>?
    @NSManaged public var c22: Array<String>?
    @NSManaged public var c23: NSArray<NSString *>?
    @NSManaged public var c24: NSObject<NSCoding>?
    @NSManaged public var c25: String?
    @NSManaged public var c26: Int?
    @NSManaged public var c27: Date?
    @NSManaged public var c28: UUID?
    @NSManaged public var c29: URL?
    @NSManaged public var c30: Data?
    @NSManaged public var c31: CGPoint?
    @NSManaged public var c32: NSMutableString?
    @NSManaged public var c33: Foo?
    @NSManaged public var c34: NSCoding?
    @NSManaged public var c35: SomeClass *?
    @NSManaged public var c36: Cls?
    @NSManaged public var c37: NSString *?
    @NSManaged public var c38: NSAttributedString?
    @NSManaged public var c39: NSCharacterSet?
    @NSManaged public var c40: NSError?
    @NSManaged public var c41: NSIndexPath?
    @NSManaged public var c42: NSTimeZone?
    @NSManaged public var c43: NSLocale?

}

extension T : Identifiable {

}
