//
//  B+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias BCoreDataPropertiesSet = NSSet

extension B {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<B> {
        return NSFetchRequest<B>(entityName: "B")
    }

    @NSManaged public var a: String?

}

extension B : Identifiable {

}
